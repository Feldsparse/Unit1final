# charles M: unit 1 final
name = input("what is your name: ")
age  = input("how old are you: ")
hobby = input("what do you do as a hobby: ")
trait = input("what is your defining trait: ")


print("Let me be sure I got this right, you are " + name + " who is " + age + " years old, and you like " + hobby + "? Well you seem like a very " + trait + " person.")


if input("was that correct? (yes/no)") == "yes":
    print("Great! Thanks for confirming.")
else:
    print("liar!")