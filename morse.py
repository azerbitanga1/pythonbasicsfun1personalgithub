english_morse_dict = {
    'A': '.-',
    'B': "-...",
    'C': '-.-.',

}

def load_file(filename: str) -> list[str]:
    """ Returns the lines in an input file.

    Args:
        filename (str): path to input file
    Returns:
        list[str]: list of lines from input file
    """
    infile = open(filename, 'r')
    lines = infile.readlines()
    infile.close()
    return lines

def main():
    print('Enter -m for english to morse and -t for morse to english.\nFollow your command with the input file name and output filename.\nCMD>', end='')
    # user_str = input()
    user_str = '-m english.txt morse.txt'
    print()
    args = user_str.split(' ')
    conversion_type, infile_name, outfile_name = args
    lines = load_file(infile_name)
    print(lines)
    if conversion_type == '-m':
        #TODO: call converted_lines = convert_english_to_morse(lines)
        pass
    elif conversion_type == '-t':
        #TODO: call converted_lines = convert_morse_to_english(lines)
        pass
    #TODO: call save_file(outfile_name, converted_lines)

if __name__ == '__main__':
    main()