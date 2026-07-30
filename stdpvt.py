#STUDY DETAILS WITH PRIVATE NOTES
#YOUR LIFE TIME EXPENSE TRACKER
import os

class password:
    def __init__(self,password,password2):
        self.password = password
        self.password2 = password2

s1 = password("SHIVAMM5","SHIVAMBMWM5")
psw = s1.password
psw2 = s1.password2

def _get_data_dir(data_dir=None):
    if data_dir is None:
        return os.path.dirname(os.path.abspath(__file__))
    return data_dir

def add_study_data(subject, time, date, description, data_dir=None):
    data_dir = _get_data_dir(data_dir)
    filepath = os.path.join(data_dir, "studata.txt")
    with open(filepath, "a") as file:
        file.write(f"your subject is {subject} time is {time} and the description = {description} all about in the date of {date}")

def get_study_data(password_input, data_dir=None):
    data_dir = _get_data_dir(data_dir)
    filepath = os.path.join(data_dir, "studata.txt")
    if password_input == psw:
        with open(filepath, "r") as file:
            return file.read()
    return None

def write_private_note(note, date, data_dir=None):
    data_dir = _get_data_dir(data_dir)
    filepath = os.path.join(data_dir, "pvtnts.txt")
    with open(filepath, "a") as file:
        file.write(f"you notes is here ||| {note} ||written at {date}")

def get_private_notes(password_input, data_dir=None):
    data_dir = _get_data_dir(data_dir)
    filepath = os.path.join(data_dir, "pvtnts.txt")
    if password_input == psw2:
        with open(filepath, "r") as file:
            return file.read()
    return None

def _ensure_data_files(data_dir=None):
    data_dir = _get_data_dir(data_dir)
    for fn in ("studata.txt", "pvtnts.txt"):
        fp = os.path.join(data_dir, fn)
        if not os.path.exists(fp):
            open(fp, "w").close()

if __name__ == "__main__":
    try:
        while True:
            print("1.adding the new study data:")
            print("2.reading all the past datas:")
            print("3.for writing any important private notes:")
            print("4. for reading private notes:")
            print("5.for exit:")
            print("6.for terms and policy")
            condt = input("your choice:")
            if condt == "1":
                sub = input("enter your subject:")
                time = input("time of study:")
                date = input("input date :")
                des = input("description:")
                add_study_data(sub, time, date, des)
                print("data added successfully||||")
            elif condt == "2":
                ps = input("enter password")
                data = get_study_data(ps)
                if data is not None:
                    print("entering........")
                    print(data)
                else:
                    print("wrong password entered||")
                    break
            elif condt == "3":
                clasinp = input("enter your private notes::")
                datye = input("enter the current date::")
                write_private_note(clasinp, datye)
                print("NOTES SAVED SUCCESSFULLY")
            elif condt == "4":
                ps2 = input("enter the password to read private notes:")
                data2 = get_private_notes(ps2)
                if data2 is not None:
                    print("entering....")
                    print(data2)
                else:
                    print("worng password error|| please enter the correct password")
                    break
            elif condt == "6":
                print("TO USE THIS CHOOSE THE OPTION BY ENTERING 1 or 2 or 3 or 4 or 5 or 6 . IN FIRST ENTERING CASE , ITS USE IS TO STORE YOUR STUDY TIME & SO YOU CAN TRACE YOUR PROGRESS , AND ALSO KEEPS YOUR PRIVATE NOTES SAFE , IT IS READ BY ONLY USING THE CORRECT PASSWORD IF YOU ENTER THE INCORRECT PASSWORD THEN YOU WILL BE GET OUTED FORM TJIS LOOP ITS CREATED TO SAFE YOUR DATA || I HOPE THAT YOU WILL UNDERSTAND CLEARLY ||| CONTACT FOR MORE INFORMATION")
                break
            elif condt == "5":
                break
            else:
                print("you have entered invalid option you can choose only by entering 1 ,2,3,4 or 5 , choose only one")
                break
    except ValueError:
        pass

    print("HOW WAS YOUR EXPERIENCE TO USE THIS PLEASE CONTACT ME AND EXPLAIN , I'M HAPPY TO KNOW THIS THAT YOU HAVE USED MY PROJECT ||||LOVE YOU CODERS||| , FIND THE ERROR AND THEN KEEP LEARNING AND KEEP EXPLORING||")
    print("MADE BY HEART")

