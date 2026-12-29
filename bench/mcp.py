"""Tests `bfff mcp` as an MCP client: both kinds of protocol versions, wrong and hostile messages,
and that the tools find the same as the command line.

usage: mcp.py BFFF [DIR]    DIR: a folder to compare on, besides the small one made here
"""
import json, os, random, subprocess, sys, tempfile, threading, time

NEW = "2026-07-28"
OLD = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"]
META = {"io.modelcontextprotocol/protocolVersion": NEW, "io.modelcontextprotocol/clientCapabilities": {}}
CLI_ENV = {**os.environ, "LC_ALL": "C.UTF-8"}
checks = 0


def check(ok, what):
    global checks
    checks += 1
    if not ok:
        sys.exit(f"FAILED: {what}")


class Server:
    def __init__(self, program, *args, cwd=None, env=None):
        self.p = subprocess.Popen([program, "mcp", *args], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=cwd, env=env)
        self.count = 0

    def raw(self, line):
        self.p.stdin.write(line + b"\n")
        self.p.stdin.flush()

    def read(self):
        line = self.p.stdout.readline()
        check(line.endswith(b"\n"), f"the server ended: {self.p.poll()} {line!r}")
        return json.loads(line.decode())  # strict: every line is UTF-8 and JSON

    def ask(self, method, params=None, new=False, **more):
        self.count += 1
        m = {"jsonrpc": "2.0", "id": self.count, "method": method, **more}
        if params is not None or new:
            m["params"] = {**(params or {}), **({"_meta": META} if new else {})}
        self.raw(json.dumps(m).encode())
        a = self.read()
        check(a["jsonrpc"] == "2.0" and a["id"] == m["id"], f"answers the request: {a}")
        return a

    def greet(self, version=OLD[0]):
        r = self.ask("initialize", {"protocolVersion": version, "capabilities": {}, "clientInfo": {"name": "test", "version": "1"}})["result"]
        self.raw(b'{"jsonrpc":"2.0","method":"notifications/initialized"}')
        return r

    def call(self, tool, new=False, **args):
        """The text, the note, and whether it failed."""
        r = self.ask("tools/call", {"name": tool, "arguments": args}, new)["result"]
        texts = [c["text"] for c in r["content"]]
        check(all(c["type"] == "text" for c in r["content"]) and 1 <= len(texts) <= 2, f"one or two texts: {r}")
        return "".join(texts[:-1]), texts[-1], r["isError"]

    def end(self):
        self.p.stdin.close()
        check(self.p.wait(10) == 0 and self.p.stdout.read() == b"", "ends quietly with its input")


def cli(program, *args):
    p = subprocess.run([program, *args], capture_output=True, env=CLI_ENV)
    check(p.returncode in (0, 1), f"{args}: {p.stderr}")
    return p.stdout.decode()


def same_lines(shown, wanted):
    """Whether the tool shows the `path:line:column:text` lines of the command line, file by file.
    It cuts long lines in another way, so of those only the place is compared."""
    last, shown = None, iter(shown.splitlines())
    for line in wanted:
        path, n, _, text = line.split(":", 3)
        if path != last:
            if last is not None and next(shown, None) != "":
                return False
            if next(shown, None) != path:
                return False
            last = path
        got = next(shown, "")
        if not got.startswith(f"{n}: ") or (len(text.encode()) <= 200 and got != f"{n}: {text}"):
            return False
    return next(shown, None) is None


def make_tree(d):
    os.mkdir(os.path.join(d, ".git"))  # .gitignore counts only in a repository
    for name, text in {
        "src/net/client.ts": "export class NetClient {}\nconst x = 1\n// netclient again\n",
        "src/net/client_test.ts": "import { NetClient } from './client'\n",
        "src/ui/button.tsx": "export const Button = 1 // net\n",
        "docs/guide.md": "Use NetClient.\n\ttabs\tand \x1b[31mcolours\n",
        "escape.c": 'puts("done\\n");\n',
        "café.txt": "über\n",
        "many.txt": "".join(f"needle {i}\n" for i in range(500)),
        "long.js": "a" * 5000 + "\n" + "é" * 150 + "findme" + "é" * 400 + "\n",
        ".gitignore": "ignored/\n",
        "ignored/secret.txt": "NetClient secret\n",
    }.items():
        p = os.path.join(d, name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
    for name in [b"bad\nname\x1b.txt", b"bad\xff.txt"]:  # the second is not UTF-8 and is left out
        with open(os.path.join(os.fsencode(d), name), "wb") as f:
            f.write(b"oddfile \xff\xfe line\n")
    with open(os.path.join(d, "outside.txt"), "w") as f:
        f.write("placeholder\n")
    os.remove(os.path.join(d, "outside.txt"))
    os.symlink("/etc/passwd", os.path.join(d, "outside.txt"))
    # a different time for each file, so that the order is settled
    for i, (at, _, names) in enumerate(sorted(os.walk(os.fsencode(d)))):
        for j, n in enumerate(sorted(names)):
            os.utime(os.path.join(at, n), (1_700_000_000 + i * 100 + j,) * 2, follow_symlinks=False)


def protocol(program, d):
    # 2026-07-28: no greeting, every request names its version
    s = Server(program, d)
    r = s.ask("server/discover", new=True)["result"]
    check(r["resultType"] == "complete" and r["supportedVersions"] == [NEW] and r["capabilities"] == {"tools": {}}, r)
    check(r["ttlMs"] > 0 and r["cacheScope"] == "private" and r["_meta"]["io.modelcontextprotocol/serverInfo"]["name"] == "bfff", r)
    tools = s.ask("tools/list", new=True)["result"]
    check(tools["resultType"] == "complete" and [t["name"] for t in tools["tools"]] == ["find_files", "grep"], tools)
    for t in tools["tools"]:
        schema = t["inputSchema"]
        check(schema["type"] == "object" and set(schema["required"]) <= set(schema["properties"]), t)
        check(t["annotations"] == {"readOnlyHint": True, "openWorldHint": False}, t)
    check("client.ts" in s.call("find_files", new=True, query="client")[0], "find_files")
    check(s.ask("ping", new=True)["error"]["code"] == -32601, "ping is gone in the new version")
    # without a version and without a greeting
    check(s.ask("tools/list")["error"]["code"] == -32602, "no version")
    e = s.ask("tools/list", {"_meta": {"io.modelcontextprotocol/protocolVersion": "1900-01-01", "io.modelcontextprotocol/clientCapabilities": {}}})["error"]
    check(e["code"] == -32022 and e["data"] == {"supported": [NEW, *OLD], "requested": "1900-01-01"}, e)
    check(s.ask("tools/list", {"_meta": {"io.modelcontextprotocol/protocolVersion": NEW}})["error"]["code"] == -32602, "no capabilities")
    s.end()

    # the older versions
    for v in [*OLD, "2099-01-01"]:
        s = Server(program, d)
        check(s.ask("ping")["result"] == {}, "ping before the greeting")
        r = s.greet(v)
        check(r["protocolVersion"] == (v if v in OLD else OLD[0]) and r["capabilities"] == {"tools": {}} and r["serverInfo"]["name"] == "bfff", r)
        check("resultType" not in s.ask("tools/list")["result"], "no new fields for old clients")
        check("client.ts" in s.call("find_files", query="client")[0], "find_files")
        s.end()

    # what is wrong gets the right error, and the server goes on
    s = Server(program, d)
    s.greet()
    for line, code, id in [
        (b"{", -32700, None), (b"nonsense", -32700, None), (b"\xff\xfe", -32700, None), (b'{"a":1} x', -32700, None),
        (b"[" * 100_000, -32700, None), (b'{"a":' * 50_000, -32700, None),
        (b"[]", -32600, None), (b"1", -32600, None), (b"null", -32600, None), (b"{}", -32600, None),
        (b'{"jsonrpc":"2.0","id":7}', -32600, 7), (b'{"jsonrpc":"2.0","id":7,"method":1}', -32600, 7),
        (b'{"jsonrpc":"1.0","id":7,"method":"ping"}', -32600, 7), (b'{"id":7,"method":"ping"}', -32600, 7),
        (b'{"jsonrpc":"2.0","id":null,"method":"ping"}', -32600, None), (b'{"jsonrpc":"2.0","id":{},"method":"ping"}', -32600, None),
        (b'{"jsonrpc":"2.0","id":7,"method":"resources/list"}', -32601, 7),
        (b'{"jsonrpc":"2.0","id":7,"method":"tools/call"}', -32602, 7), (b'{"jsonrpc":"2.0","id":7,"method":"tools/call","params":[1]}', -32602, 7),
        (b'{"jsonrpc":"2.0","id":7,"method":"tools/call","params":{"name":"rm"}}', -32602, 7),
    ]:
        s.raw(line)
        a = s.read()
        check(a["error"]["code"] == code and a["id"] == id, f"{line[:80]!r}: {a}")
    # no answers: notifications, answers, empty lines; ids come back as they were
    for line in [b"", b"  \t", b'{"jsonrpc":"2.0","method":"notifications/cancelled","params":{"requestId":1}}', b'{"jsonrpc":"2.0","method":"tools/call"}',
                 b'{"jsonrpc":"2.0","id":3,"result":{}}', b'[{"jsonrpc":"2.0","method":"x"}]']:
        s.raw(line)
    for id in ["a\"b\\c\n\u2028é", "", 0, -5, 2**53 + 1, 1.5]:
        s.raw(json.dumps({"jsonrpc": "2.0", "id": id, "method": "ping"}).encode())
        a = s.read()
        check(a == {"jsonrpc": "2.0", "id": id, "result": {}}, f"id {id!r}: {a}")
    s.raw(b'[{"jsonrpc":"2.0","id":1,"method":"ping"},{"jsonrpc":"2.0","method":"x"},5,{"jsonrpc":"2.0","id":2,"method":"ping"}]')
    a = s.read()
    check([x["id"] for x in a] == [1, None, 2] and a[1]["error"]["code"] == -32600, a)
    s.end()


def wrong_calls(program, d):
    s = Server(program, d)
    s.greet()
    for tool, args, words in [
        ("find_files", {}, "`query` is missing"), ("find_files", {"query": 5}, "`query` has to be a string"),
        ("find_files", {"query": "x", "path": "src"}, "no argument `path`, only query, limit, offset"),
        ("find_files", {"query": "x", "limit": "many"}, "`limit` has to be"), ("find_files", {"query": "x", "offset": -1}, "`offset` has to be"),
        ("find_files", {"query": "x", "limit": 1e300}, "`limit` has to be"), ("find_files", {"query": "**/*.ts x"}, "is a glob"),
        ("grep", {}, "`pattern` is missing"), ("grep", {"pattern": ""}, "is empty"), ("grep", {"pattern": "a\nb"}, "one line"),
        ("find_files", {"query": "a " * 501}, "longer than"), ("grep", {"pattern": "a" * 1001}, "longer than"), ("grep", {"pattern": "a", "filter": "a " * 501}, "longer than"),
        ("find_files", {"query": "café"}, "only have ASCII"), ("grep", {"pattern": "x", "filter": "*.{ts,tsx}"}, "is a glob"), ("grep", {"query": "x"}, "no argument `query`"),
    ]:
        text, note, failed = s.call(tool, **args)
        check(failed and text == "" and words in note, f"{tool} {args}: {note}")
    for args in [[], 5, "x"]:
        r = s.ask("tools/call", {"name": "grep", "arguments": args})["result"]
        check(r["isError"], f"arguments {args}: {r}")
    # what models send for numbers
    for n in [3, 3.0, "3", None]:
        check(s.call("grep", pattern="needle", limit=n)[0].count("needle") == (n and 3 or 50), f"limit {n!r}")
    s.end()


def results(program, d):
    s = Server(program, d)
    s.greet()
    found = lambda **a: s.call("find_files", **a)[0].splitlines()
    grep = lambda **a: s.call("grep", **a)[0]
    check(found(query="buton") == ["src/ui/button.tsx"], "a typo")
    check(set(found(query="client *.ts !test")) == {"src/net/client.ts"}, "constraints")
    check(s.call("find_files", query="zzzqqq") == ("", "No file matches.", False), "nothing found")
    check("ignored/secret.txt" not in found(query="", limit=200), "ignored files stay out")
    # hostile names and contents cannot break a line or reach a terminal
    odd = [x for x in found(query="", limit=200) if x.startswith("bad")]
    check(len(odd) == 1 and odd[0] == "bad\\x0Aname\\x1B.txt", f"odd name: {odd}")
    check(grep(pattern="oddfile").splitlines()[1] == "1: oddfile \ufffd\ufffd line", "invalid UTF-8")
    check("2: \ttabs\tand \\x1B[31mcolours" in grep(pattern="colours"), "control characters")
    # the pattern is literal, also where the command line would see a constraint
    exact = grep(pattern="NetClient").splitlines()
    check(len(exact) == 8 and "ignored" not in "".join(exact) and "3: // netclient again" not in exact, f"case: {exact}")
    check(grep(pattern="netclient", filter="src/net/ !test").splitlines() == ["src/net/client.ts", "1: export class NetClient {}", "3: // netclient again"], "smart case")
    check(grep(pattern="// net", filter="*.tsx *.md").splitlines() == ["src/ui/button.tsx", "1: export const Button = 1 // net"], "extensions")
    check(grep(pattern="export", filter="button").splitlines()[0] == "src/ui/button.tsx", "a word in the path")
    check(grep(pattern="net/ *.ts") == "" and grep(pattern="!test") == "", "no constraints in the pattern")
    check(grep(pattern='done\\n"') == 'escape.c\n1: puts("done\\n");\n', "a backslash and an n")
    check(found(query="caf")[0] == "café.txt" and grep(pattern="über") == "café.txt\n1: über\n", f"other letters: {found(query='caf')} {grep(pattern='über')}")
    check(s.call("find_files", query="ab " * 333)[2] is False and s.call("grep", pattern="x" * 1000)[2] is False, "as long as allowed")
    check(s.call("grep", pattern="qqzz")[1].startswith("No line matches in"), "nothing found")
    # nothing outside the folder
    check(grep(pattern="root:") == "", "links are not followed")
    long = grep(pattern="findme").splitlines()[1]
    check(long.startswith("2: ...é") and long.endswith("é...") and "findme" in long and len(long.encode()) < 230, f"long line: {long}")
    # pages
    lines, at = [], 0
    while True:
        text, note, _ = s.call("grep", pattern="needle", limit=200, offset=at)
        lines += text.splitlines()[1:]
        if "there are more" not in note:
            break
        at = int(note.split("offset ")[1].split(".")[0])
    check(lines == [f"{i + 1}: needle {i}" for i in range(500)], f"grep pages: {len(lines)}")
    check(s.call("grep", pattern="needle", offset=9999)[0] == "" and s.call("find_files", query="", offset=9999)[0] == "", "past the end")
    # every call sees the files as they are
    p = os.path.join(d, "src", "brandnew.ts")
    with open(p, "w") as f:
        f.write("freshly written\n")
    check(found(query="brandnew") == ["src/brandnew.ts"] and grep(pattern="freshly") == "src/brandnew.ts\n1: freshly written\n", "a new file")
    os.remove(p)
    check(found(query="brandnew") == [] and grep(pattern="freshly") == "", "a deleted file")
    s.end()


def same_as_cli(program, d, seed, indexed):
    """The tools and the command line on names and words from the folder itself."""
    rng = random.Random(seed)
    paths = [p for p in cli(program, "find", d, "", "--limit", "0").splitlines()]
    paths = [p.split("\t", 2)[2] for p in paths if "\\x" not in p]
    with tempfile.TemporaryDirectory() as cache:
        env = {**CLI_ENV, "XDG_CACHE_HOME": cache}
        s = Server(program, d, *(["--indexed"] if indexed else []), env=env)
        s.greet()
        for _ in range(25):
            name = os.path.basename(rng.choice(paths))
            q = rng.choice([name, name[:5], name[1:].replace("e", "", 1), name.lower()[:8] + " src/"])
            want = [x.split("\t", 2)[2] for x in cli(program, "find", d, q, "--limit", "60").splitlines()]
            got = s.call("find_files", query=q, limit=30)[0].splitlines() + s.call("find_files", query=q, limit=30, offset=30)[0].splitlines()
            check(got == want, f"find {q!r}: {got[:5]} {want[:5]}")
        compared = 0
        for _ in range(12):
            try:
                with open(os.path.join(d, rng.choice(paths)), encoding="utf-8") as f:
                    words = [w for w in f.read(20000).split() if w.isalnum() and len(w) > 3]
            except (OSError, UnicodeDecodeError):
                continue
            if not words:
                continue
            w = rng.choice(words)
            text, note, failed = s.call("grep", pattern=w, limit=40)
            want = [x for x in cli(program, "grep", d, w, "--limit", "40").splitlines()][:40]
            check(not failed and len(want) > 0 and same_lines(text, want), f"grep {w!r}: {note}")
            compared += 1
        check(compared > 5, f"only {compared} greps to compare")
        s.end()


def garbage(program, d, seed):
    """Changed messages: whatever comes in, the server stays up and answers in JSON."""
    rng = random.Random(seed)
    s = Server(program, d)
    s.greet()
    good = [json.dumps(m, ensure_ascii=False).encode() for m in [
        {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "grep", "arguments": {"pattern": "NetClient é", "filter": "*.ts !test src/", "limit": 5, "offset": 1}}},
        {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "find_files", "arguments": {"query": "client.ts:12 \\*x", "limit": "5"}, "_meta": META}},
        {"jsonrpc": "2.0", "id": "x", "method": "initialize", "params": {"protocolVersion": "2025-11-25"}}]]
    for i in range(3000):
        b = bytearray(rng.choice(good))
        for _ in range(rng.randint(1, 6)):
            at = rng.randrange(len(b))
            what = rng.randrange(4)
            if what == 0: b[at] = rng.randrange(256)
            elif what == 1: del b[at:at + rng.randint(1, 12)]
            elif what == 2: b[at:at] = rng.choice([b'"', b"{", b"}", b"[", b"\\u0000", b"\\ud800", b"-1", b"1e999", b"null", bytes(rng.randrange(256) for _ in range(4))])
            else: b[at:at] = b[rng.randrange(len(b)):][:20]
            if not b: b = bytearray(b"{")
        s.raw(bytes(b).replace(b"\n", b" "))
        s.raw(b'{"jsonrpc":"2.0","id":"after-%d","method":"ping"}' % i)
        while True:
            a = s.read()
            if isinstance(a, dict) and a.get("id") == f"after-{i}":
                break
    s.end()


def shrinking_file(program):
    """Another program keeps emptying and rewriting a large file. Reading it through a memory map
    would end the server with a bus error."""
    with tempfile.TemporaryDirectory() as d:
        text = b"a line of text\n" * 500_000 + b"needle\n"
        fd = os.open(os.path.join(d, "large.txt"), os.O_CREAT | os.O_WRONLY)
        os.pwrite(fd, text, 0)
        stop = threading.Event()

        def rewrite():
            while not stop.is_set():
                os.ftruncate(fd, 0)
                os.pwrite(fd, text, 0)

        s = Server(program, d)
        s.greet()
        writer = threading.Thread(target=rewrite, daemon=True)
        writer.start()
        end = time.monotonic() + 3
        while time.monotonic() < end:
            check(not s.call("grep", pattern="absent")[2], "a grep while a file shrinks")
        stop.set()
        writer.join()
        check(s.call("grep", pattern="needle")[0] == "large.txt\n500001: needle\n", "a grep afterwards")
        s.end()
        os.close(fd)


def main():
    program = os.path.abspath(sys.argv[1])
    with tempfile.TemporaryDirectory() as d:
        d = os.path.realpath(d)
        make_tree(d)
        protocol(program, d)
        wrong_calls(program, d)
        results(program, d)
        for seed in range(3):
            garbage(program, d, seed)
        shrinking_file(program)
        s = Server(program, cwd=d)
        s.greet()
        check("client.ts" in s.call("find_files", query="client")[0], "the current folder is the default")
        s.end()
        for args, cwd in [(["/no/such/folder"], None), ([os.path.join(d, "many.txt")], None), (["--nonsense"], d), ([], "/")]:
            p = subprocess.run([program, "mcp", *args], stdin=subprocess.DEVNULL, capture_output=True, cwd=cwd)
            check(p.returncode in (1, 2) and p.stdout == b"" and p.stderr, f"mcp {args}: {p}")
    if len(sys.argv) > 2:
        for indexed in [False, True]:
            same_as_cli(program, os.path.realpath(sys.argv[2]), 1, indexed)
    print(f"mcp: {checks} checks ok")


main()
