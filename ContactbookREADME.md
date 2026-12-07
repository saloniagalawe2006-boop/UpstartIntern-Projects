# Contact Book

A contact book that runs in the terminal. Contacts are saved in a JSON file, so they are still there when you run it again.

## How to run
A menu comes up. Type a number from 1 to 6 and press Enter.
1. Add contact
2. List contacts
3. Search contacts
4. Edit contact
5. Delete contact
6. Quit

The contacts are saved in contacts.json. The file is created by the program, so you don't need to make it yourself.

## Sample run
Choose 1-6: 1
Name: Saloni
Phone: 9123456789
Email: saloniagalawe@gmail.com
Contact added.

Choose 1-6: 3
Search name: saloni

Found 1 contact(s):
1. Saloni | 9123456789 | saloniagalawe@gmail.com

Choose 1-6: 4
----- All contacts -----
1. Saloni | 9123456789 | saloniagalawe@gmail.com
2. aryan agalawe | aryanagalawe@gmail.com | aryanagalawe@gmail.com
Enter the contact number: 2
Press Enter to keep the old value.
Name [aryan agalawe]: Aryan
Phone [aryanagalawe@gmail.com]: 9312345676
Email [aryanagalawe@gmail.com]: aryanagalawe@gmail.com
Contact updated.

## What it does

- Add, list, search, edit and delete, each one in its own function.
- Search works with part of a name and ignores capital letters, so "sal" finds "Saloni".
- If contacts.json is missing or broken, the program starts with an empty list and does not crash.
- The file is saved after every add, edit and delete, so nothing is lost on restart.

## Decisions I made

- Each contact is a dictionary (name, phone, email) and all of them are kept in a list.
- Name is required. Phone and email can be left empty.
- For edit and delete you pick the contact by its number in the list, not by its phone number.
- In edit, pressing Enter keeps the old value.
- Delete asks y/n first so a contact is not removed by mistake.
