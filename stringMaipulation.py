def reverse_words(sentence):
    words = sentence.split(" ") 
    reversed_words = [word[::-1] for word in words]
    return " ".join(reversed_words)      

def main():
    text = "hello world from python"
    print("Reversed Sentence:", reverse_words(text))

if __name__ == "__main__":
    main()
