import os, platform
print("Usuario:", os.getenv("USER"))
print("Sistema:", platform.system(), platform.release())
