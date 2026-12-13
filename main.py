import sys
from stats import get_num_words, get_char_counts, print_report, chars_dict_to_sorted_list

def get_book_text(path_to_file:str)-> str:
	with open(path_to_file) as f:
		file_contents=f.read()
	return file_contents

def main():
	if len(sys.argv)<2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
	book_path=sys.argv[1]
	str=get_book_text(book_path)
	
	
	print_report(book_path, str)
main()
