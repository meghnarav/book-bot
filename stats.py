def get_num_words(text:str)->int:
	words=text.split()
	return len(words)

def get_char_counts(text:str)->str:
	counts: dict[str,int]={}
	for char in text:
		lowered=char.lower()
		if lowered in counts:
			counts[lowered]+=1
		else:
			counts[lowered]=1
	return counts

def sort_on(pair:tuple[str,int])->int:
	return pair[1]

def chars_dict_to_sorted_list(d:dict[str,int])->list[tuple[str,int]]:
	l=[]
	for i in d:
		v=d[i]
		l.append((i,v))
	l=sorted(l, key=sort_on, reverse=True)
	return l


def print_report(book_path, str):
	
	n=get_num_words(str)
	print("============ BOOKBOT ============")
	print(f"Analyzing book found at {book_path}...")
	
	print("----------- Word Count ----------")
	print(f"Found {n} total words")
	
	cc=get_char_counts(str)
	l=chars_dict_to_sorted_list(cc)
	for c in l:
		if c[0].isalpha():
			d=cc[c[0]]
			print(f"{c[0]}: {d}")
	
	print("============= END ===============")
