# Built-in Tool Catalog

This catalog is generated from `src/tools.c` tool registrations (`.name` / `.description` pairs).

- Source: `src/tools.c`
- Total built-in tools: 123

Regeneration:

```bash
./scripts/gen_tool_catalog.sh
```

| Tool | Description |
|---|---|
| <code>Agent</code> | Claude-compatible sub-agent task alias. |
| <code>AskUserQuestion</code> | Show an interactive multi-question dialog to collect structured input from the user. Use when a response merits clarification. Supports option lists with descriptions, conditional branching (show_if), computed options (options_cmd), free-text + 'chat about this' escape hatches, and reopen-by-id to append follow-up questions while preserving prior answers. Returns {status:submit\\|cancel\\|chat\\|no_tty, answers:[{id,header,value,selected[],custom,answered}]}. |
| <code>Bash</code> | Claude-compatible shell runner. Use Write/write_file for durable artifacts; declare verify_path/verify_paths when shell creates files. |
| <code>Edit</code> | Claude-compatible alias for edit_file. |
| <code>EndOfLoopConstruct</code> | Continue, modify, break, complete, or unwind live loop constructs. action=continue/recur can replace the active MetaConstruct DSL program; action=break/complete exits. exit_break_conditions=true resets iteration and restores done/max-turn overrides. |
| <code>EnterPlanMode</code> | Enter Claude-compatible advisory plan mode. |
| <code>ExitPlanMode</code> | Exit Claude-compatible advisory plan mode. |
| <code>Glob</code> | Claude-compatible file glob search. |
| <code>Grep</code> | Claude-compatible content search with glob/output_mode/head_limit support. |
| <code>LoopConstructStatus</code> | Inspect the live recursive MetaConstruct stack, parsed continue/break expressions, counters, override flags, ontology metadata, mutable graph nodes/edges, traversal state, dyads, MapReduce jobs, SRM/metrology and catalog/order state, effects, reward dynamics, learning signals, policies, decisions, attractors, prompt games, refinement rules, and schema rewrite rules. |
| <code>Read</code> | Claude-compatible alias for read_file. |
| <code>Task</code> | Claude-compatible task agent alias. |
| <code>TaskList</code> | Return the Claude-compatible todo list state. |
| <code>TodoWrite</code> | Claude-compatible todo list state writer. |
| <code>WebFetch</code> | Claude-compatible URL fetch/extract. |
| <code>WebSearch</code> | Claude-compatible web search alias. |
| <code>Write</code> | Claude-compatible alias for verified atomic write_file. |
| <code>agent</code> | Agent management: spawn, status, output, wait, race, kill. |
| <code>agent_wait</code> | Wait for agent(s) to complete. |
| <code>agentic_commerce</code> | Agentic commerce protocol registry: list/status/coverage/plan for ACP, UCP, AP2, x402, Stripe MPP/SPT, Visa, Mastercard, and clearing watchlist protocols. |
| <code>alpha_vantage</code> | Alpha Vantage financial data API. Supports 100+ functions: time series (TIME_SERIES_DAILY, TIME_SERIES_INTRADAY), technical indicators (SMA, EMA, RSI, MACD, BBANDS, STOCH, ADX, CCI, OBV, ATR, VWAP), fundamentals (OVERVIEW, INCOME_STATEMENT, BALANCE_SHEET, EARNINGS), macro (CPI, REAL_GDP, UNEMPLOYMENT, TREASURY_YIELD), commodities (WTI, BRENT, NATURAL_GAS, GOLD_SILVER_SPOT), forex (CURRENCY_EXCHANGE_RATE, FX_DAILY), crypto (DIGITAL_CURRENCY_DAILY), options (REALTIME_OPTIONS), news (NEWS_SENTIMENT). |
| <code>append_file</code> | Append content, fsync it, and verify appended bytes on disk. |
| <code>base64</code> | Base64 encode/decode (legacy). |
| <code>base64_tool</code> | Base64 encode/decode. |
| <code>bash</code> | Run a shell command. Use write_file/append_file for durable artifacts; declare verify_path/verify_paths when shell creates files. |
| <code>browser</code> | Browser operations: snapshot, extract, viewport, outline. |
| <code>calc</code> | Evaluate math expressions. |
| <code>code_search</code> | Search codebase by symbol or pattern. |
| <code>compile</code> | Compile source code. |
| <code>computer</code> | Control the local desktop like a human: screenshot, mouse_move, left_click, right_click, middle_click, double_click, triple_click, left_click_drag, key (combos like cmd+a), type, scroll, cursor_position, wait. Coordinates are display points [x,y]; a fresh screenshot is attached after each action so you can see the result. |
| <code>context_compact</code> | Compress old conversation history to reclaim tokens. |
| <code>context_recall</code> | Retrieve persisted tool results. No args = list available keys. |
| <code>context_status</code> | Context window self-awareness: tokens, schema overhead, recommendations. |
| <code>contract_ingest</code> | Bulk-fetch all open Kalshi events+markets into contracts.db. Persists title, settlement_date, strike, underlying, YES/NO meanings, prices. Run before searching. |
| <code>contract_ingest_all</code> | Exhaustive historical ingestion: fetch ALL settled Kalshi markets via cursor pagination into contracts.db. Can take minutes for full history. Use max_pages to control depth. |
| <code>contract_landscape</code> | Contract database summary: total/open/settled counts, breakdown by underlying asset, settlement date distribution, newest contracts. |
| <code>contract_lookup</code> | Get full contract context for a ticker or all markets in an event. Returns title, YES/NO meanings, settlement_date, strike, underlying, close_time, prices. |
| <code>contract_new_issues</code> | Detect NEW contracts not yet in contracts.db. Fetches current open events, diffs against stored contracts, returns only new issues. Run periodically (e.g. every hour) to catch new market listings. |
| <code>contract_search</code> | Semantic search over persisted contracts. Natural language queries: 'Bitcoin above 90000', 'Fed rate cut March', 'Chicago temperature'. Uses FTS5 full-text search. |
| <code>copy_file</code> | Copy a file or directory. |
| <code>cron_parse</code> | Parse a cron expression. |
| <code>curl_raw</code> | Raw curl command execution. |
| <code>cwd</code> | Get current working directory. |
| <code>date</code> | Get current date/time or parse dates. |
| <code>delete_file</code> | Delete a file or empty directory. |
| <code>diff</code> | Compare two files or strings. |
| <code>discover_tools</code> | List available tools by category or search. |
| <code>disk_usage</code> | Disk usage for a path. |
| <code>docker</code> | Docker operations. |
| <code>download_file</code> | Download a file from URL. |
| <code>edit_file</code> | Edit file by replacing old_string with new_string. |
| <code>env_get</code> | Get environment variable. |
| <code>eval</code> | Evaluate a math expression. |
| <code>file_info</code> | Get file metadata (size, permissions, timestamps). |
| <code>find_files</code> | Find files by name pattern (glob). |
| <code>git</code> | Git operations: status, diff, log, commit, add, branch, stash, clone, push, pull. |
| <code>github_search</code> | Search GitHub repos, code, issues. |
| <code>governance</code> | Governance controls: status, authorize, checkpoint, budget, audit, param. |
| <code>grep_files</code> | Search file contents with regex. |
| <code>hmac</code> | Compute HMAC-SHA256. |
| <code>http_request</code> | Make HTTP requests (GET/POST/PUT/DELETE). |
| <code>ipc</code> | Inter-process communication: send, recv, agents, scratch_put, scratch_get, task_submit, task_list, set_role. |
| <code>jina_embed</code> | Compute embeddings via Jina v4 API. Returns 1024d float vectors for semantic similarity. |
| <code>jina_search</code> | AI-powered web search via Jina AI. Returns structured results with titles, URLs, and descriptions. |
| <code>jq</code> | Process JSON with jq expressions. |
| <code>kalshi</code> | Kalshi prediction market. Actions: markets, events, search, orderbook, trades, series, candlesticks, weather, snapshot, event_detail, daily (read); positions, balance, portfolio, fills, open_orders (account); create_order, batch_create, cancel_order, cancel_all, amend_order (trade); historical_markets, historical_trades, historical_cutoff (history). |
| <code>killswitch</code> | Kill switch control: trigger, resolve, status. |
| <code>knowledge_base</code> | KB operations: ingest, search, deep_search, list, get, delete, arxiv_search, arxiv_ingest. |
| <code>legion</code> | Legion agent system: spawn, status, find. |
| <code>list_directory</code> | List directory contents with file info. |
| <code>load_tools</code> | Dynamically load tools into the active register file. Provide at least one of: names (comma-separated), tools (array), or category. |
| <code>md5</code> | Compute MD5 hash of text. |
| <code>memory_tier</code> | Three-tier memory: store, recall, promote, forget, status. |
| <code>mkdir</code> | Create directory (with parents). |
| <code>move_file</code> | Move or rename a file/directory. |
| <code>net</code> | Native networking: mesh P2P (libsodium encrypted), HTTP/TLS server/client (mbedTLS), bridge fleet ops, remote tool invocation. Actions: mesh/status, mesh/peers, mesh/send, mesh/broadcast, mesh/connect, http/post, http/status, bridge/fleet, bridge/exec, bridge/send, bridge/bus_put, bridge/bus_get, remote. |
| <code>network</code> | Network diagnostics: dns, ping, port_check, port_scan, netstat, cert, traceroute, whois, interfaces, websocket. |
| <code>nws</code> | NWS API: forecast (lat/lon), hourly, station_obs (METAR station), alerts (by state), stations (near lat/lon), discussion (NWS office AFD). Free, no auth. |
| <code>ooda</code> | OODA loop discipline (Talons): begin, observe, orient, decide, complete, status. |
| <code>page_file</code> | Page through a large file. |
| <code>parallel_search</code> | Fan out web search to multiple providers (Jina, Tavily, Brave) concurrently. Returns merged results from all available providers. |
| <code>pets</code> | Companion sprites for background agents. action=roster shows live background-agent pets (face, status, cost, activity sparkline); gallery shows a species sampler; roll shows a single deterministic pet for a seed string. Each agent deterministically hatches the same pet from its id/task. |
| <code>pheromone</code> | Pheromone coordination (Wings): deposit, sense, status. |
| <code>pipeline</code> | Pipeline execution and chaining. |
| <code>playbook</code> | ACE playbook: read, add, tag, remove, search, gc, inject. |
| <code>playbook_add</code> | Add entry to ACE playbook. |
| <code>playbook_search</code> | Search ACE playbook. |
| <code>plot</code> | Render data as a Unicode chart (returns ANSI/Unicode art). Types: line, bar, column, area, scatter, hist, heatmap, box, candlestick, gauge, sparkline, pie, waterfall, bullet, lollipop, slope, ecdf, calendar, ridgeline, violin, bignum. Uses subpixel Braille (2x4 dots/cell) for line/scatter/area/ridgeline, eighth-block bars, and 256-color heatmaps/calendars. Inline-printable and usable as a display artifact. |
| <code>polymarket</code> | Polymarket prediction market. Actions: markets, events, categories, prices, book, trades, search, resolved, resolved_events, whale_trades, leaderboard, history (read); balance, positions, open_orders, api_keys, derive_api_key (account); create_order, cancel_order, cancel_all (trade); relayer_deploy, relayer_approve, relayer_execute, relayer_status (relayer). |
| <code>prediction</code> | Cross-platform prediction market ops: scan, weather, snapshot, arb, semantic_match, cross_delta, movers, cache_refresh, cache_query, historical. |
| <code>ps</code> | List running processes. |
| <code>python</code> | Run Python code. |
| <code>random_bytes</code> | Generate random bytes (hex). |
| <code>read_file</code> | Read file with line numbers. Use offset/limit for large files. |
| <code>research_probe</code> | Deep research probe on a topic. |
| <code>run_command</code> | Run a shell command with optional artifact verification. |
| <code>sandbox_run</code> | Run command in sandboxed container. |
| <code>scratchpad</code> | Read/write scratchpad for temporary data. |
| <code>self_assess</code> | Quick self-evaluation of current session performance. Returns efficiency score, top issues, and recommendations. No input required. |
| <code>self_exit</code> | Gracefully exit the agent loop. |
| <code>self_exiting</code> | Legacy alias for self_exit. |
| <code>self_improve</code> | Run the self-improvement loop: summary, consolidate, acknowledge suggestions, load/save history. Actions: summary\\|consolidate\\|acknowledge\\|history\\|save. |
| <code>semver_compare</code> | Compare two semantic versions. |
| <code>sha256</code> | Compute SHA-256 hash of text. |
| <code>slack_post</code> | Post message to Slack. |
| <code>sqlite</code> | Execute SQLite queries. |
| <code>ssh_command</code> | Run command on remote host via SSH. |
| <code>strategy</code> | Trading strategies: completeness, binary_fade, stale_snipe, kelly, spread_scan. |
| <code>swarm</code> | Swarm orchestration: create, map_reduce, status, collect, budget, spawn_executor, spawn_provider, create_executor_swarm, executor_status, topology_list, topology_run, task_profile. map_reduce fans out 'tasks' as parallel workers then spawns a 'coordinator' sub-agent that synthesizes their outputs into one result (hierarchical map→reduce; workers may recurse). |
| <code>synoptic</code> | Synoptic Data real-time weather station observations (ASOS/METAR). Actions: latest (current obs), timeseries (historical), nearesttime, metadata, precip, kalshi_stations (all 29 Kalshi cities). Requires SYNOPTIC_API_TOKEN. |
| <code>sysinfo</code> | System info: CPU, memory, OS. |
| <code>systematic</code> | Systematic trading: ingest_polymarket, ingest_kalshi, analytics, signals. |
| <code>talons</code> | Competitive execution (Talons): goal, advance, tournament, recommend, status. |
| <code>tavily_search</code> | Web search via Tavily. |
| <code>token_audit</code> | Audit token usage across conversation. |
| <code>trading</code> | Trading ops: arb_execute, arb_monitor, portfolio, risk_check, risk_configure. |
| <code>url_parse</code> | Parse a URL into components. |
| <code>uuid</code> | Generate a UUID v4. |
| <code>vos_status</code> | Virtual OS subsystem status. |
| <code>weather</code> | Get weather data for a location. |
| <code>wings_talons_status</code> | Unified Wings+Talons+Immune system status. |
| <code>workflow</code> | Workflow management: plan, status, checkpoint, resume, heartbeat, dead-letter, reprocess, validate, smoke. |
| <code>write_file</code> | Create/overwrite a file atomically, fsync it, and verify bytes on disk. Creates parent dirs. |
