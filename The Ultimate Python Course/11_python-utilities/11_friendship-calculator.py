
VOWEL="aeiou";

def friendship_calculator(name1, name2):
    point = 0;
    # if both name length is same then adding 10 points
    if(len(name1) == len(name2)):
        point += 10;
    
    # finding that the matching characters between two names, based on adding the points
    for char in name1:
        idx = name2.find(char);
        if(idx != -1):
            point += 10;
    
    # finding that both names have vowel or not and based on that we add the point
    for v in VOWEL:
        idx1 = name1.find(v);
        idx2 = name1.find(v);
        
        if(idx1 != -1 or idx2 != -1):
            point += 10;
            
    return min(100, point); #whatever the minimun is we return that so point shouldnot exceed to 100




print("\n👥 Welcome to the Friendship Calulator 🧮");
name1 = input("Write 1st friend's name: ").strip().lower();
name2 = input("Write 2nd friend's name: ").strip().lower();

print(f"\nBoth Friendship Compatibility Score: {friendship_calculator(name1, name2)}%");
