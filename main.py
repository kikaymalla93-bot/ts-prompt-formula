"""Write the one-shot TypeScript prompt formula to entry.txt.

Design choices, in my own words: the formula is a paste-ready template, not
an essay. It opens with a senior staff engineer role so the agent optimises
for production quality, then four bracketed placeholders ({APP}, {STACK},
{FEATURES}, {CONSTRAINTS}) make it reusable for any project by filling in
four blanks. The middle block names the failure modes AI-written TypeScript
actually ships with - escape hatches that silence the compiler, unvalidated
data at the boundary, swallowed errors, invented library APIs - and bans
each one by name, because vague advice like "write clean code" changes
nothing. The closing block is the part most prompts skip: a verification
loop that forces the agent to run the gates itself and show proof (commands,
exit codes, test count, a manual smoke test) before it may claim the app is
shipped, which turns "done" from a vibe into evidence.
"""

import os

ENTRY = """Act as a senior staff TypeScript engineer; build {APP} in one pass. Stack {STACK}; features {FEATURES}; constraints {CONSTRAINTS}.
Non-negotiables:
1. strict:true (+noUncheckedIndexedAccess). No any, @ts-ignore/@ts-expect-error, non-null !, or as-cast escapes. Outside data enters as unknown, parsed/validated at boundary; inside, trust types.
2. Explicit errors: Result<T,E> or discriminated unions; throw only for bugs. No silent catch/swallowed rejections; every failure handled or shown to user.
3. Small pure functions, effects at edges. Never invent APIs: check version/docs first.
4. Tests per feature incl. edge/error cases that fail if logic breaks.
Before claiming done, verify: typecheck, lint, build, tests all green, zero warnings. Smoke-test app end to end ({SMOKE: key flow}). Show proof: commands, exit codes, test count, manual checks. Anything failing/untested: say so; never claim shipped without evidence. Ask only if blocked; else decide, note assumption, keep going."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
