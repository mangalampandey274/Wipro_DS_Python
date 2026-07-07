def sort_colors(color_string):
    colors = color_string.split('-')
    colors.sort()
    return '-'.join(colors)

if __name__ == "__main__":
    input1 = "green-red-yellow-black-white"
    print(sort_colors(input1))
    
    input2 = "PINK-BLUE-TAN-PURPLE"
    print(sort_colors(input2))