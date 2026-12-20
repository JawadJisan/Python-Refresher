import sys
import sysconfig

print("python:", sys.version.split()[0])
print("interpreter:", sys.executable)
print("in a virtual env?", sys.prefix != sys.base_prefix)
print("packages install into:", sysconfig.get_paths()["purelib"])
print("first places imports look:", sys.path[:3])
