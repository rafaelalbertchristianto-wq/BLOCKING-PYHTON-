IMPORT TURTLE
from PIL import Image
def save_as_jpg ( canvas , filename):


def drawRectangle ( ttl , x , yx width , height ):
    """ Draw a rectangle of dimensions width and height , with upper
    ttl . up ()
    ttl . goto (x , y)
    ttl . setheading (0)
    ttl . down ()
    for i in range (2) :
        ttl . forward ( witdh )
        ttl . right (90)
        ttl . forward ( height )
        ttl . right (90)
    ttl . up ()
def drawTriangle ( ttl , x1 , y1 , x2 , y2 , x3 , y3 , color ) :
    ttl . penup (
    ttl . got ( x1 , y1 )
    ttl . pendown ()
    ttl . goto ( x2 , y2)
    ttl . goto  ( x3 , y3)
    ttl . penup ()

def fillTriangle ( ttl , x1 , y1 , x2 , y2 , x3 , y3 , color ) :

    ttl . fillcolor ( color )
    ttl . begon_fill ()
    drawTriangle 9 ( ttl , x1 , y1 , x2 , y2 , x3 , y3, co )
    ttl . end_fill ()

    
    turtle . setup (1500 , 1000 , 0, 0)
    myBlue = "3003882"
    myYellow = "#FCD647"
    myRed = "#D12421"
    myGreen = "#007336"
    myWhite = "#FFFFFF