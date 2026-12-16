import html

from pyscript import document

# the committees in ss club and their following members
inte = {"Lex Basillio", "Brian Siongco", "Damien Francisco"}
comms = {"Vanya Garcia", "Juliana Reyes"}
advoc = {"Loriz Santos", "Rojiniah Tungul", "Guia Suarez", "Sean Lee"}
acad = {"Zia Sio", "Juan Cruz", "Kristen Gorospe", "Kate Sunga"}


def show_members():
    """Combine all clubs and display the members in alphabetical order."""
    # we UNITE all the members using union 
    all_members = inte | comms | advoc | acad

    # sorted() puts the names in A-Z order
    member_list = sorted(all_members)

    # Put each name on its own line
    names = "<br>".join(html.escape(name) for name in member_list)

    document.getElementById("output").innerHTML = (
        "<h3>Updated Club Members</h3>" + names)


def add_member(event):
    global inte

    # Get what the user typed
    first = document.getElementById("fname").value.strip()
    last = document.getElementById("lname").value.strip()

    # Join first and last name; stop if nothing was typed
    full_name = f"{first} {last}".strip()
    if not full_name:
        return

    # Add the new member to the Interact club, then refresh the list
    inte = inte | {full_name}
    show_members()

    # Clear the text fields
    document.getElementById("fname").value = ""
    document.getElementById("lname").value = ""
# Show the starting list when the page first loads
show_members()
