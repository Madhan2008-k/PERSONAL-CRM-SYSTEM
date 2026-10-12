```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Personal CRM System</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f2f4f8;
            margin: 0;
            padding: 20px;
        }

        .container {
            max-width: 1000px;
            margin: auto;
            background: white;
            padding: 25px;
            border-radius: 10px;
        }

        h1, h2 {
            text-align: center;
            color: #4338a5;
        }

        input, textarea, button {
            width: 100%;
            padding: 10px;
            margin: 7px 0;
            box-sizing: border-box;
        }

        button {
            background: #4338a5;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }

        button:hover {
            background: #302579;
        }

        .contact {
            background: #f5f3ff;
            padding: 15px;
            margin-top: 15px;
            border-left: 5px solid #4338a5;
            border-radius: 5px;
        }

        .contact button {
            width: auto;
            padding: 8px 12px;
            margin-right: 5px;
        }

        .edit {
            background: #e69500;
        }

        .delete {
            background: #dc3545;
        }

        .followup {
            color: #b45309;
            font-weight: bold;
        }

        .notes {
            overflow-wrap: anywhere;
        }
    </style>
</head>

<body>

<div class="container">

    <h1>Personal CRM System</h1>

    <h2>Add / Edit Contact</h2>

    <form id="contactForm">

        <input type="hidden" id="contactId">

        <input type="text" id="name"
               placeholder="Full Name" required>

        <input type="tel" id="phone"
               placeholder="Phone Number" required>

        <input type="email" id="email"
               placeholder="Email Address" required>

        <input type="text" id="company"
               placeholder="Company Name">

        <textarea id="notes"
                  placeholder="Contact Notes or Interaction History"></textarea>

        <label for="followup">Follow-up Date:</label>
        <input type="date" id="followup">

        <button type="submit" id="saveButton">Add Contact</button>

    </form>

    <h2>Contact List</h2>

    <input type="text" id="search"
           placeholder="Search by name, phone or company">

    <div id="contactList"></div>

</div>

<script>
    let contacts =
        JSON.parse(localStorage.getItem("contacts")) || [];

    let nextId = contacts.reduce(
        (max, contact) => Math.max(max, contact.id), 0
    ) + 1;

    const form = document.getElementById("contactForm");
    const contactList = document.getElementById("contactList");

    function saveContacts() {
        localStorage.setItem("contacts", JSON.stringify(contacts));
    }

    function displayContacts() {
        contactList.replaceChildren();

        const searchText =
            document.getElementById("search").value.toLowerCase();

        const filteredContacts = contacts.filter(contact =>
            contact.name.toLowerCase().includes(searchText) ||
            contact.phone.toLowerCase().includes(searchText) ||
            contact.company.toLowerCase().includes(searchText)
        );

        if (filteredContacts.length === 0) {
            contactList.textContent = "No contacts found.";
            return;
        }

        filteredContacts.forEach(contact => {
            const div = document.createElement("div");
            div.className = "contact";

            const heading = document.createElement("h3");
            heading.textContent = contact.name;

            const phone = document.createElement("p");
            phone.textContent = "Phone: " + contact.phone;

            const email = document.createElement("p");
            email.textContent = "Email: " + contact.email;

            const company = document.createElement("p");
            company.textContent = "Company: " + (contact.company || "Not provided");

            const notes = document.createElement("p");
            notes.className = "notes";
            notes.textContent = "Notes: " + (contact.notes || "No notes");

            const followup = document.createElement("p");
            followup.className = "followup";
            followup.textContent = "Follow-up: " +
                (contact.followup || "Not scheduled");

            const editButton = document.createElement("button");
            editButton.textContent = "Edit";
            editButton.className = "edit";
            editButton.addEventListener("click", () => editContact(contact.id));

            const deleteButton = document.createElement("button");
            deleteButton.textContent = "Delete";
            deleteButton.className = "delete";
            deleteButton.addEventListener("click", () => deleteContact(contact.id));

            div.append(
                heading, phone, email, company, notes, followup,
                editButton, deleteButton
            );

            contactList.appendChild(div);
        });
    }

    form.addEventListener("submit", function(event) {
        event.preventDefault();

        const name = document.getElementById("name").value.trim();
        const phone = document.getElementById("phone").value.trim();
        const email = document.getElementById("email").value.trim();
        const company = document.getElementById("company").value.trim();
        const notes = document.getElementById("notes").value.trim();
        const followup = document.getElementById("followup").value;
        const contactId = document.getElementById("contactId").value;

        if (!name || !phone || !email) {
            alert("Please enter the name, phone number and email.");
            return;
        }

        if (followup && followup < new Date().toLocaleDateString("en-CA")) {
            alert("Please select today or a future follow-up date.");
            return;
        }

        const contactData = {
            name,
            phone,
            email,
            company,
            notes,
            followup
        };

        if (contactId) {
            const index = contacts.findIndex(
                contact => contact.id === Number(contactId)
            );

            if (index !== -1) {
                contacts[index] = {
                    id: Number(contactId),
                    ...contactData
                };
            }
        } else {
            contacts.push({
                id: nextId++,
                ...contactData
            });
        }

        saveContacts();
        form.reset();

        document.getElementById("contactId").value = "";
        document.getElementById("saveButton").textContent = "Add Contact";

        displayContacts();
    });

    function editContact(id) {
        const contact = contacts.find(contact => contact.id === id);

        if (!contact) return;

        document.getElementById("contactId").value = contact.id;
        document.getElementById("name").value = contact.name;
        document.getElementById("phone").value = contact.phone;
        document.getElementById("email").value = contact.email;
        document.getElementById("company").value = contact.company;
        document.getElementById("notes").value = contact.notes;
        document.getElementById("followup").value = contact.followup;

        document.getElementById("saveButton").textContent = "Update Contact";

        window.scrollTo({ top: 0, behavior: "smooth" });
    }

    function deleteContact(id) {
        if (confirm("Are you sure you want to delete this contact?")) {
            contacts = contacts.filter(contact => contact.id !== id);

            saveContacts();
            displayContacts();
        }
    }

    document.getElementById("search")
        .addEventListener("input", displayContacts);

    displayContacts();
</script>

</body>
</html>
```
