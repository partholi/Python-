
def encode(text):
    lis = text.split()
    encoded_lis = []
    for i,j in enumerate(lis):

        if len(j) < 3:
            copy_lis = j[::-1]
            encoded_lis.append(copy_lis)
        else:
            copy_lis = "shk" + j[1:] + j[0] + "djs"
            encoded_lis.append(copy_lis)
    return " ".join(encoded_lis)
    

def decode(text):
    words = text.split()
    decode_text = []
    for word in words:
        if len(word) < 3:
            decode_text.append(word[::-1])
        else:
            temporary = word[-4]+word[3:-4]   
            decode_text.append(temporary)
    return " ".join(decode_text)         

if __name__ == "__main__":
    want_decode = False
    want_encode = False

    permition = input("Do you want to encode or decode the text : ")

    if permition.lower() == "decode":
        want_decode = True
        want_encode = False
        input_str = input("Enter the string you want to decode : ")
        decoded_string = decode(input_str)
        print(decoded_string)

    elif permition.lower() == "encode":
        want_decode = False
        want_encode = True
        input_str = input("Enter the string you want to encode : ")
        encoded_string = encode(input_str)
        print(encoded_string)

    else:
        print("Enter 'decode' if you want to Decode or Enter 'encode' if you want to decode")    