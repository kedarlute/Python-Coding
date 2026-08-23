import os 
def main():
    print("Number of cores are : ", os.cpu_count()) # 12
    print("Number of PRocess count  are : ", os.process_cpu_count())

if __name__ == "__main__":
    main()

#Ctrl-/ to comment block 
# OS routines for NT or Posix depending on what system we're on.

# This exports:

# all functions from posix or nt, e.g. unlink, stat, etc.
# os.path is either posixpath or ntpath
# os.name is either 'posix' or 'nt'
# os.curdir is a string representing the current directory (always '.')
# os.pardir is a string representing the parent directory (always '..')
# '''''''