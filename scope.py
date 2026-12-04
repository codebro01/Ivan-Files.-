# We have local and global variables. Global variables are accessible from anywhere inside the file while the local
#variables are only accessible right inside the block that are created

x = 15

def printX():
    y = 10
    print(x, y)
printX()