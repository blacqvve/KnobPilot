from knobpilot import deps


def test_lazy_finder_caches_and_rechecks():
    t = [0.0]
    calls = []
    found = [None]

    def finder():
        calls.append(1)
        return found[0]

    f = deps.LazyFinder(finder, interval=30, clock=lambda: t[0])
    assert f.get() is None and f.get() is None
    assert len(calls) == 1          # throttled
    t[0] = 31
    assert f.get() is None and len(calls) == 2
    found[0] = "/x/media-control"
    t[0] = 70
    assert f.get() == "/x/media-control"
    found[0] = None
    t[0] = 500
    assert f.get() == "/x/media-control" and len(calls) == 3  # cached once found


def test_find_prefers_brew_dirs_then_which():
    ex = lambda p: p == "/usr/local/bin/brew"
    assert deps.find_brew(which=lambda n: "/w/brew", exists=ex) == "/usr/local/bin/brew"
    assert deps.find_brew(which=lambda n: "/w/brew", exists=lambda p: False) == "/w/brew"
    assert deps.find_brew(which=lambda n: None, exists=lambda p: False) is None


def test_install_commands():
    assert deps.install_commands("/b") == [["/b", "tap", "ungive/media-control"], ["/b", "install", "media-control"]]


def test_ensure_already_installed():
    out = []
    assert deps.ensure_media_control(dry_run=True, run=lambda c: 1 / 0, out=out.append,
                                     which=lambda n: None, exists=lambda p: p.endswith("/media-control")) == 0


def test_ensure_no_brew():
    out = []
    assert deps.ensure_media_control(dry_run=True, out=out.append, which=lambda n: None, exists=lambda p: False) == 1
    assert "brew.sh" in out[0]


def test_ensure_runs_commands_and_stops_on_failure():
    ran = []
    state = {"mc": False}

    def run(c):
        ran.append(c)
        if c[1] == "install":
            state["mc"] = True
        return 0

    ex = lambda p: p == "/opt/homebrew/bin/brew" or (state["mc"] and p == "/opt/homebrew/bin/media-control")
    import sys
    sys.platform  # darwin check bypassed via dry_run=False only on mac; force
    orig = deps.sys.platform
    deps.sys.platform = "darwin"
    try:
        assert deps.ensure_media_control(run=run, out=lambda s: None, which=lambda n: None, exists=ex) == 0
        assert [c[1] for c in ran] == ["tap", "install"]
        assert deps.ensure_media_control(run=lambda c: 1, out=lambda s: None, which=lambda n: None,
                                         exists=lambda p: p == "/opt/homebrew/bin/brew") == 1
    finally:
        deps.sys.platform = orig
