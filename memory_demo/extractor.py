"""After-turn write decision (FR1, FR2, FR3, FR17): one LLM call per turn, through Mem0's extraction phase.

This is the extraction phase of Mem0 (Chhikara et al. 2025, section 2.1), run as Mem0 runs it (`extract`): the
conversation formatted by Mem0 (`parse_messages`, "Input:"), our rules as its custom fact extraction prompt, and the
answer read as Mem0 reads it, a list of facts ("term: meaning"); the same answer also rates the applied terms. From
the latest exchange, with the earlier messages as context, the LLM picks out what is worth keeping.
`extract_structured` is the same decision as one structured tool call (MEMORY_EXTRACTION=structured), kept for
comparison: on 19 Nov both saved the same things and gave the same exact answers (evals/REPORT.md). Users do not have to say "remember that": a definition
stated in passing is enough. Only what the user said counts, never the assistant's own reading. Comparing it with what
memory already holds (Mem0's update phase) happens next, in `consolidate`.

Memory keeps shared vocabulary only: definitions of terms and relations that colleagues could use. Nothing about the
user themself is saved (how they want answers, what they look after, likes, a name only they use), so whether a saved
item may reach colleagues is decided by the user's share switch alone, never by a model.

A definition is stored in words only, never as SQL: the assistant that uses it writes its own query. So the words keep
every exact detail that pins the meaning down (codes, labels, names, numbers, the texts a message contains). The SQL
that ran this turn, when the caller passes it, helps get those details exactly right."""

from __future__ import annotations

import json
from typing import Literal

from langchain_core.language_models import BaseChatModel
from pydantic import BaseModel, Field, ValidationError



class MemoryOp(BaseModel):
    op: Literal["add", "update", "withdraw"]
    item_type: Literal["term", "relation"]
    term: str | None = Field(None, description="The user's term, as they write it (for a relation: the component or "
                                               "group it is about).")
    meaning: str = Field(description="What it means, one sentence in plain language, with every exact value, code, "
                                     "name or text that pins it down.")
    target_item_id: str | None = Field(None, description="For update/withdraw: the id of the memory item it changes.")
    evidence: Literal["correction", "stated", "inferred"] = Field(
        description="correction: the user corrected how the assistant read something. stated: the user said it "
                    "themself, whether or not they asked to remember it. inferred: only the assistant's own reading.")
    is_joke: bool = Field(False, description="True when the definition is clearly a joke or nonsense.")


class TermRelevance(BaseModel):
    item_id: str = Field(description="Id of a memory item applied this turn.")
    level: Literal["high", "medium", "low"]
    reason: str = Field(description="Why, in a few words.")


class MemoryOps(BaseModel):
    ops: list[MemoryOp] = Field(default_factory=list)
    relevance: list[TermRelevance] = Field(
        default_factory=list, description="One entry per applied term or relation: how well it fitted this turn.")


SYSTEM = """You maintain the shared vocabulary of a data assistant that answers questions over data with SQL: what words
mean in the work of this user and their colleagues. After each turn you decide whether the user taught a definition
worth keeping. Most turns teach none.

Save a definition whenever the user states it. They do not have to ask you to remember it: one said in passing counts
("by X I mean Y", "X is Y", "we call Y X", "no, X means Y"). Infer it only from the user's own words:
- term: what a word, name or abbreviation means in their work, e.g. "memory errors" = correctable DDR and parity
  errors, "the noisy rack" = rack R37, "SOMARIS10" = the software platform their CT scanners run on.
- relation: how components or event groups relate, e.g. a node card contains compute and I/O cards.

Save only what a colleague could use. A definition is true for anyone who uses the word the same way; it still counts
when the user says "for me", "I mean" or "in my view", and a name the user says they or their colleagues use ("we
call R12 the quiet rack") is a term. Never save anything about the user themself: how they want answers ("keep it
short", "always show a table", "I only care about rack R37"), what they look after or are responsible for ("I look
after racks R30 to R37", "I'm on call for the I/O nodes"), their likes, dislikes, opinions and private life ("I like
apples", "I like SOMARIS10", "LINKCARD alerts are mostly noise", "I went to Egypt last summer"), or a name that only
makes sense for them ("my rack" = the rack they look after).

The strongest evidence is the user correcting how the assistant interpreted something ("no, X means Y").
Do NOT save either: one-off parameters of a single question (a rack, a date range, a limit); questions and
hypotheticals; anything about other people (what a colleague or manager thinks or wants); temporary things (plans,
deadlines, appointments); passwords and other secrets; data about customers or patients; background the org
directory already has (their team, manager, when they joined); the assistant's own interpretation of a term that the
user neither stated nor confirmed (that is evidence=inferred, and it is never saved).
Set is_joke=true for definitions that are clearly jokes or nonsense: they are not saved.
A name the user marks as said in jest ("ha", "haha", "lol", ";)") is a joke too, even when it sounds plausible. A
smiley alone (":)") does not make it one.

Memory items applied this turn are already remembered: never add them again just because they were used. Only return
an op for one when the user corrects or refines it; then return op=update with its target_item_id.
If the user states a meaning that is already listed under 'Memory items applied this turn' (applied, or another
meaning in use), in other words or not, still return it as op=add: memory recognises it and counts the user as
holding that meaning.
When the user restates or corrects a term listed there or among their own definitions, change only what they change:
every detail of the listed meaning that they leave out still holds, unless they say it no longer does. A shorter
restatement is the same meaning, so return the listed meaning word for word. E.g. if "link errors" = LINKCARD errors
of severity FATAL: "link errors are LINKCARD errors" is that same meaning; "no, link errors are severity ERROR"
changes only the severity (LINKCARD errors of severity ERROR); "link errors are LINKCARD errors of any severity"
drops the severity.
If the user asks to forget something, return op=withdraw with its target_item_id.
`meaning` is the definition only, one sentence, without repeating the term. It is all that a colleague's assistant
gets when it writes its own SQL for the term, so it must select exactly the same events without guessing: keep every
exact detail that pins it down, such as codes and labels, component, level and type names, numbers and ranges, and
the exact texts a message contains or starts with (in quotes, as written). Take these details from the user's words
and, when the SQL that ran this turn implements the user's definition, from that SQL's conditions (never its date
range, grouping or limit). Never add a detail that neither the user nor that SQL gave. A meaning is never a query:
when the user gives the definition as SQL, write its conditions in words (the table, columns and values it selects).
Write the term as the user writes it.
Earlier messages of the conversation are context only: save only what the latest user message states (it may refer
back to them, e.g. "it is our scanner software" after a question about SOMARIS10).

Also rate every applied term or relation for how well it fitted what the user asked this turn:
- high: the question is about exactly this term and the remembered meaning fits what the user meant
- medium: the term came up, but the remembered meaning fits only partly or mattered only in passing
- low: it matched by wording, but the user probably meant something else, or it played no role in the answer
Judge from the question, the answer and the SQL; this is your own judgement, not a rule check."""


MAX_MESSAGE, MAX_ANSWER, MAX_SQL = 4000, 2000, 2000  # characters of each part that reach the model
RECENT = 6  # earlier user messages passed as context (Mem0 uses the last m=10 messages of both sides)
ANSWER_WITH_TOOL = "\n\nAlways answer by calling the MemoryOps tool, with an empty ops list when there is nothing to remember."


def _applied_text(applied: list[dict]) -> str:
    """Applied items with the other meanings in use, so the model can tell a new wording from a new meaning."""
    lines = []
    for a in applied:
        if a.get("scope") == "unresolved":
            lines.append(f"- {a['term']}: not defined for this user (only other departments define it)")
        else:
            whose = {"personal": "theirs", "team": "their team's", "department": "their department's",
                     "gold": "official"}.get(a.get("scope"), "")
            lines.append(f"- [{a['item_id']}] {a.get('term')} ({whose}): {a['meaning']}")
        for alt in a.get("alternatives") or []:
            where = f"{alt['department']} department" if alt.get("department") else alt["scope"]
            lines.append(f"    another meaning in use [{alt['item_id']}] ({where}): {alt['meaning']}")
    return "\n".join(lines) or "none"


def extract_structured(
    llm: BaseChatModel,
    previous_answer: str | None,
    user_message: str,
    answer: str,
    applied: list[dict],
    own: list[dict],
    sql: list[str] | None = None,
    recent: list[str] | None = None,
) -> MemoryOps:
    """`own`: the user's own definitions saved earlier (so a correction or "forget" can name one).
    `sql`: the SQL that ran this turn (optional; it helps word a definition exactly).
    `recent`: the user's earlier messages in this conversation, oldest first (context only)."""
    own_txt = "\n".join(f"- [{p['item_id']}] {p.get('term')}: {p['meaning']}" for p in own) or "none"
    earlier = "\n".join(f"- {m[:300]}" for m in (recent or [])[-RECENT:]) or "none"
    human = (
        f"Earlier user messages in this conversation (context only):\n{earlier}\n\n"
        f"Previous assistant answer:\n{(previous_answer or 'none')[:MAX_ANSWER]}\n\n"
        f"User message:\n{user_message[:MAX_MESSAGE]}\n\n"
        f"Assistant answer to it:\n{answer[:MAX_ANSWER]}\n\n"
        f"SQL that ran to answer it (last one is final):\n"
        f"{chr(10).join(q[:MAX_SQL] for q in (sql or [])[-3:]) or 'none'}\n\n"
        f"Memory items applied this turn:\n{_applied_text(applied)}\n\n"
        f"The user's own definitions saved earlier:\n{own_txt}"
    )
    # Offered as a normal tool, not forced: Claude on Databricks rejects a forced tool_choice.
    msg = llm.bind_tools([MemoryOps]).invoke([("system", SYSTEM + ANSWER_WITH_TOOL), ("human", human)])
    call = next((tc for tc in getattr(msg, "tool_calls", []) or [] if tc["name"] == "MemoryOps"), None)
    return parse(call["args"]) if call else MemoryOps()


# ---- Mem0's extraction phase (the default) ---------------------------------------------------------------------
# Our rules as Mem0's custom fact extraction prompt; only what the model returns differs from `extract_structured`:
# Mem0's list of facts, not our structured ops. A fact has no field for a joke, an id or "the assistant only inferred
# it", so the rules say what not to return and a forget names the term. The ratings of the applied terms come in the
# same JSON answer, next to the facts.
MEM0_FACTS = """

Answer with a JSON object {"facts": [...], "relevance": [...]}.
facts: one string per definition the user taught in their last message, and an empty list when there is none (most
turns):
- a term: "<term>: <meaning>", e.g. "the noisy rack: rack R37, which produces by far the most events"
- a relation: "relation <component or group>: <meaning>", e.g. "relation node card: a node card contains compute and
  I/O cards"
- a request to forget one of the user's own definitions: "forget: <term>"
relevance: one entry per applied term or relation, {"item_id": "<its id>", "level": "high", "medium" or "low",
"reason": "<a few words>"}.
The input starts with context from memory and the SQL that ran (system), then the conversation."""


def _mem0_prompt() -> str:
    text = SYSTEM
    for old, new in (
            (" (that is evidence=inferred, and it is never saved).", "."),
            ("Set is_joke=true for definitions that are clearly jokes or nonsense: they are not saved.",
             "Never return a definition that is clearly a joke or nonsense."),
            ("Only return\nan op for one when the user corrects or refines it; then return op=update with its "
             "target_item_id.", "Only return\na fact for one when the user corrects or refines it: the new "
                                "definition, under the same term."),
            ("still return it as op=add: memory", "still return it: memory"),
            ("If the user asks to forget something, return op=withdraw with its target_item_id.",
             'If the user asks to forget one of their definitions, return "forget: <term>".'),
            ("`meaning` is the definition only", "The meaning is the definition only")):
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    return text + MEM0_FACTS


MEM0_SYSTEM = _mem0_prompt()


def extract(llm: BaseChatModel, previous_answer: str | None, user_message: str, answer: str,
            applied: list[dict], own: list[dict], sql: list[str] | None = None,
            recent: list[str] | None = None) -> MemoryOps:
    """What to remember from this turn, through Mem0's extraction phase: the turn formatted as Mem0 formats it
    (`parse_messages`, "Input:"), our rules as its custom fact extraction prompt, and its answer read as Mem0 reads it.
    `own`: the user's own definitions saved earlier (so a correction or "forget" can name one).
    `sql`: the SQL that ran this turn (optional; it helps word a definition exactly).
    `recent`: the user's earlier messages in this conversation, oldest first (context only)."""
    from mem0.memory.utils import normalize_facts, parse_messages, remove_code_blocks

    from .middleware import message_text

    own_txt = "\n".join(f"- [{p['item_id']}] {p.get('term')}: {p['meaning']}" for p in own) or "none"
    context = (f"SQL that ran to answer the last user message (last one is final):\n"
               f"{chr(10).join(q[:MAX_SQL] for q in (sql or [])[-3:]) or 'none'}\n\n"
               f"Memory items applied this turn:\n{_applied_text(applied)}\n\n"
               f"The user's own definitions saved earlier:\n{own_txt}")
    messages = [{"role": "system", "content": context}]
    messages += [{"role": "user", "content": m[:300]} for m in (recent or [])[-RECENT:]]
    if previous_answer:
        messages.append({"role": "assistant", "content": previous_answer[:MAX_ANSWER]})
    messages += [{"role": "user", "content": user_message[:MAX_MESSAGE]},
                 {"role": "assistant", "content": answer[:MAX_ANSWER]}]
    text = remove_code_blocks(message_text(llm.invoke([("system", MEM0_SYSTEM),
                                                        ("human", f"Input:\n{parse_messages(messages)}")])))
    try:
        data = json.loads(text, strict=False)
    except ValueError:
        data = final_answer(text)
    data = data if isinstance(data, dict) else {}
    facts = _listed(data.get("facts"))
    rated = []
    for raw in _listed(data.get("relevance")) if isinstance(data.get("relevance"), (list, str)) else []:
        try:
            rated.append(TermRelevance(**raw))
        except (ValidationError, TypeError):
            pass
    return MemoryOps(ops=fact_ops(normalize_facts(facts if isinstance(facts, list) else []), applied, own),
                     relevance=rated)


def final_answer(text: str) -> dict:
    """The answer object in text around it. The model sometimes revises itself and writes a second answer after the
    first ("Hmm, let me refine: {...}"), which no JSON parser reads as one document: the last complete object with
    facts is its final answer (seen on 7 Dec in 2 of 30 runs of a correction, both answers right, nothing saved)."""
    decoder, found, i = json.JSONDecoder(strict=False), [], text.find("{")
    while i != -1:
        try:
            obj, end = decoder.raw_decode(text, i)
        except ValueError:
            i = text.find("{", i + 1)
            continue
        if isinstance(obj, dict):
            found.append(obj)
        i = text.find("{", end)
    return next((o for o in reversed(found) if "facts" in o), found[-1] if found else {})


def fact_ops(facts: list[str], applied: list[dict], own: list[dict]) -> list[MemoryOp]:
    """Mem0 facts as ops: "term: meaning", "relation component: meaning", "forget: term" (one of the user's own
    definitions, or the applied one)."""
    from .consolidate import same_term

    ops = []
    for fact in facts:
        head, sep, rest = fact.partition(":")
        head, rest = head.strip().strip('"'), rest.strip()
        if not sep or not head or not rest:
            continue
        if head.lower() == "forget":
            target = next((i["item_id"] for i in [*own, *applied]
                           if i.get("term") and i.get("scope") != "unresolved" and same_term(i["term"], rest)), None)
            if target:
                ops.append(MemoryOp(op="withdraw", item_type="term", term=rest, meaning="", target_item_id=target,
                                    evidence="stated"))
            continue
        kind = "term"
        if head.lower().startswith("relation "):
            kind, head = "relation", head[len("relation "):].strip()
        ops.append(MemoryOp(op="add", item_type=kind, term=head, meaning=rest, evidence="stated"))
    return ops


def parse(args: dict) -> MemoryOps:
    """The model's answer; an op or rating that does not fit the schema is dropped instead of failing the turn.
    Some models send a list as a JSON string; that is read too."""
    args = {k: _listed(v) for k, v in args.items()}
    try:
        return MemoryOps(**args)
    except ValidationError:
        ops, rated = [], []
        for raw in args.get("ops") or []:
            try:
                ops.append(MemoryOp(**raw))
            except (ValidationError, TypeError):
                pass
        for raw in args.get("relevance") or []:
            try:
                rated.append(TermRelevance(**raw))
            except (ValidationError, TypeError):
                pass
        return MemoryOps(ops=ops, relevance=rated)


def _listed(value):
    """A list that arrived as its JSON text; anything else as it is (an unreadable string becomes no entries)."""
    if not isinstance(value, str):
        return value
    try:
        parsed = json.loads(value)
    except ValueError:
        return []
    return parsed if isinstance(parsed, list) else []
