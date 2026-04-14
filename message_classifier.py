positive_words = ["fantastic","amazing","love","wonderful","joy"]
negative_words = ["terrible","awful","hateful","horrible","sad"]


user_message = input("Enter your message: ").lower()

p_word_count =0
n_word_count =0




for word in user_message.split(): 
    if word in positive_words:
        p_word_count +=1
    elif word in negative_words:
        n_word_count +=1

        
if p_word_count > n_word_count:
    print("Your message is positive!")
elif n_word_count > p_word_count:
    print("Your message is negative") 
elif n_word_count == p_word_count:
    print("Your message is neutral")