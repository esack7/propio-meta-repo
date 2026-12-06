# Codex vs. Propio session comparison

Date: 2026-12-04

Status: findings; implementation recommendations

## Scope

Two runs answered the same prompt with the same model (`gpt-6.1-sol`, ChatGPT account access), about two minutes apart:

> Tell me about codex session 01a23419-6082-7c11-990a-020cac899e97

| Agent | Session | Record |
| --- | --- | --- |
| Codex CLI 0.174.0 (VS Code) | `01a24351-ee47-75a1-ac08-1ff0f36a8c46` | `~/.codex/sessions/2026/12/04/rollout-2026-12-04T15-09-32-01a24351-….jsonl` |
| Propio | `2026-12-04T23-09-16.955Z-61b8c5` (run `3a5028ad-0a89-491a-b736-1dd989530541`) | `~/.propio/sessions/9d4094…/` session JSON and trace JSONL |

Source references are pinned to propio-agent commit `f7a04e0bb48999164730e2d830ae2106700ea618`.

## Results

| | Codex | Propio |
| --- | --- | --- |
| Time | 58s | 81s (about 9s waiting for the user to approve `bash`) |
| Model calls / tool calls | 6 / 5 | 10 / 9 |
| Input tokens | 273k (234k cached, 86%) | 116k (68k cached, 58%) |
| **Input tokens not served from cache** | **~38k** | **~48k** |
| Output tokens | 1.3k | 2.5k |
| Calls that found nothing | 0 | 3 (`rg` search, two guesses at the log format) |

### Answer quality

Both answers are accurate, and quality is about even.

- **Codex** is tighter. It correctly reports that `subagents-and-skills` finished: 7 slices merged, PRs #158–#164.
- **Propio** has more detail: the linked Claude review sessions, the CI run link, the Node version, and the npm authentication work. It skips the `subagents-and-skills` outcome and only says the session "started with" it.

### Why Codex was faster

- It has a built-in tool for reading another session's history (`mcp__codex_tui__read_thread`).
- It knows its own log format, so it filtered for final answers (`phase == "final_answer"`) on the first try. Propio guessed a field (`channel == "final"`) that isn't in the log, got nothing back, and had to try again.
- It ran several commands in one step (`Promise.allSettled` inside its exec tool).
- It wasted one step by reading the `openai-docs` skill and dumping its tool list (about 43k tokens, truncated).

Codex's starting context is about 25k tokens, against about 8k for Propio. Propio still sent more tokens that weren't served from cache, which comes from issues 1 and 2 below.

## Issues with Propio

### 1. Earlier tool outputs get cut to 1,500 characters while the model is still working

- In `src/context/promptBuilder.ts` (`appendTurnEntries`, around lines 653–683), only the newest tool result is sent in full. Every earlier result in the same turn falls back to a 1,500-character preview (`DEFAULT_SUMMARY_MAX_CHARS`, `src/context/conversationManager.ts:46`).
- The trace shows each request carrying exactly one full tool output (`prompt_plan_selected.includedArtifactIds` has one entry per iteration).
- The model loses evidence it already collected. Steps 12 and 16 both re-ran nearly the same script to list the user messages again, because the first output (10.8k characters) had been cut.
- This happens with a 922k-token context window and prompts of only 5–15k tokens, so the cut isn't needed to save space.

### 2. Prompt caching stops working after the system prompt

- Cached input was exactly 7,552 tokens on every one of the 9 requests after the first (the first had no cache hits).
- Swapping a full tool result for its preview changes text the model has already seen. The cached prefix then no longer matches, and everything after the system prompt is re-sent at full cost each round.
- This is why Propio sent more tokens that weren't served from cache than Codex, despite a much smaller prompt.

### 3. Read-only commands still need approval

The first command was just `ls` and `rg`, but the run waited about 9s for the user to approve `bash`.

### 4. Untidy session file

- `reasoningContent` stores the function-call JSON again, duplicating `toolCalls`.
- Token usage is only in the trace files, not in the session entries.

### 5. One empty search isn't explained

The first `rg` search found nothing, though the session ID is in the log file. Errors were hidden (`2>/dev/null`), so it's unclear whether `rg` is missing from Propio's shell PATH or something else went wrong.

## Recommendations

Highest impact first:

1. **Keep tool results in full within a turn**, up to `artifactInlineCharCap` (12k) or a token budget. Shrink them only under real context pressure, or when the turn ends. This fixes both the repeated work and the cache misses.
2. **Never rewrite messages the model has already seen.** If something must be shortened, do it once, at a stable point such as turn end or summary refresh. Track the cache hit rate in the trace as a regression metric. It is 0.58 for this run.
3. **Let read-only commands run without approval** (`ls`, `rg`, `cat`, `find`, `git status/log`, read-only `sqlite3`), or add a read-only bash setting.
4. **Allow several tool calls per step** and run independent ones in parallel.
5. Smaller items:
   - Store per-request usage on assistant entries.
   - Stop duplicating tool calls into `reasoningContent`.
   - Consider a built-in "read session" tool, which made this task cheap for Codex.

Fixing items 1 and 2 would probably cut Propio's model calls and uncached input to Codex's level or lower, since it starts with a much smaller prompt.
