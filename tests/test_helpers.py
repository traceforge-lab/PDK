import importlib.util, pathlib, subprocess, tempfile, unittest
def module(name):
    p=pathlib.Path(__file__).resolve().parents[1]/"scripts"/(name+".py")
    s=importlib.util.spec_from_file_location(name,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
mem=module("memory"); ctx=module("context")
class Helpers(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.root=pathlib.Path(self.tmp.name).resolve()
        subprocess.run(["git","init","-q",str(self.root)],check=True)
        (self.root/"main.cpp").write_text("void animateEyes() {}\n")
    def tearDown(self): self.tmp.cleanup()
    def test_memory(self):
        self.assertEqual(mem.load(self.root,"design")["status"],"MISSING")
        mem.save(self.root,"design","approved eyes",["main.cpp"])
        self.assertEqual(mem.load(self.root,"design")["status"],"SOURCE_MATCH")
        (self.root/"unrelated.txt").write_text("new")
        self.assertEqual(mem.load(self.root,"design")["status"],"SOURCE_MATCH")
        (self.root/"main.cpp").write_text("changed")
        self.assertEqual(mem.load(self.root,"design")["changed_sources"],["main.cpp"])
        self.assertEqual(mem.load(self.root,"design")["status"],"STALE")
    def test_unverified(self):
        mem.save(self.root,"design","proposal",[])
        self.assertEqual(mem.load(self.root,"design")["status"],"UNVERIFIED_NOTE")
    def test_unsafe(self):
        with self.assertRaises(ValueError): mem.save(self.root,"design","note",["../outside"])
    def test_log(self):
        p=self.root/"build.log"; raw="compiling\n"*1000+"error: undefined reference\n"*10+"build failed\n"; p.write_text(raw)
        out=ctx.summarize(p); self.assertIn("repeated 10x",out); self.assertIn("build failed",out); self.assertEqual(p.read_text(),raw)
if __name__=="__main__": unittest.main()
