import datetime

name = input("Enter your name: ").strip();
age = int(input("Enter your age: ").strip());
city = input("Enter your city: ").strip();
profession = input("Enter your profession: ").strip();
hobby = input("Enter your hobby: ").strip();



if ((not isinstance(name, str)) or (not isinstance(city, str)) or (not isinstance(profession, str)) or (not isinstance(hobby, str))):
  raise TypeError("name, city, profession and hobby should be in string");

if(not isinstance(age, int)):
  raise TypeError("age must be an integer");


print(f"Hello! My name is {name.capitalize()}. I'm {age} years old and live in {city.capitalize()}.\nI work as a {profession.capitalize()} and I absolutely enjoy playing {hobby.capitalize()} in my free time.\nNice to meet you!\nLogged on: {datetime.date.today().isoformat()}")
