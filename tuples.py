colors = ("red", "green", "violet", "brown", "grey")
print(colors[0])
#print(colors.append("pink"))
#colors[1] = "yellow"

convertedColors = list(colors)
convertedColors[1] = "yellow"
convertedColors.append("pink")
print(convertedColors)
colorsToTuple = tuple(convertedColors)
print(colorsToTuple)

#upacking a tuple
red, green, violet, brown, grey = colors
print(violet)

# unpack the colorsToTurple
# print only color purple. 



