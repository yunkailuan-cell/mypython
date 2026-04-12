import importlib
def asd():
    module=__import__('importteat')
    module.main()
def asd1():
    from basic.importtest import importteat
    importteat.main()
def asd2():
    mod=importlib.import_module('importteat')
    mod.main()
if __name__ == "__main__":
    asd1()