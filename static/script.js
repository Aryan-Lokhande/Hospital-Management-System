const apiUrl = 'http://localhost:5000/api';

// Convert ObjectId to string when needed
function getObjectId(patient) {
    return patient._id.$oid || patient._id;
}

// Function to toggle the form visibility
function toggleForm() {
    const formContainer = document.getElementById('patientForm');
    formContainer.style.display = formContainer.style.display === 'none' || formContainer.style.display === '' ? 'block' : 'none';
    clearForm();
}

/************************************************************************ Inventory *****************************************************************************************************/


// Function to fetch inventory items from MySQL and display them
function fetchInventory() {
    fetch('/api/inventory') // Endpoint to fetch inventory items
        .then(response => response.json())
        .then(data => {
            const inventoryList = document.getElementById('inventoryList');
            inventoryList.innerHTML = '';
            data.forEach(item => {
                inventoryList.innerHTML += `
                    <tr>
                        <td>${item.id}</td>
                        <td>${item.name}</td>
                        <td>${item.quantity}</td>
                        <td>${item.restockLevel}</td>
                        <td>${item.lastUpdated}</td>
                        <td>
                            <button onclick="updateInventory(${item.id})">Update</button>
                            <button onclick="deleteInventory(${item.id})">Delete</button>
                        </td>
                    </tr>
                `;
            });
        });
}

// Function to add an inventory item
function addInventory() {
    const name = document.getElementById('inventoryItem').value;
    const quantity = document.getElementById('itemQuantity').value;
    const restockLevel = document.getElementById('restockLevel').value;

    fetch('/api/inventory', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ name, quantity, restockLevel })
    })
        .then(response => response.json())
        .then(data => {
            fetchInventory(); // Refresh inventory list
            // Clear input fields
            document.getElementById('inventoryItem').value = '';
            document.getElementById('itemQuantity').value = '';
            document.getElementById('restockLevel').value = '';
        });
}

// Function to update an inventory item
function updateInventory(id) {
    const name = prompt('Enter new item name:');
    const quantity = prompt('Enter new quantity:');
    const restockLevel = prompt('Enter new restock level:');

    fetch(`/api/inventory/${id}`, {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ name, quantity, restockLevel })
    })
        .then(response => response.json())
        .then(data => {
            fetchInventory(); // Refresh inventory list
        });
}

// Function to delete an inventory item
function deleteInventory(id) {
    fetch(`/api/inventory/${id}`, {
        method: 'DELETE'
    })
        .then(response => response.json())
        .then(data => {
            fetchInventory(); // Refresh inventory list
        });
}

// Initial fetch to load inventory items
fetchInventory();

/************************************************************************ Staff *****************************************************************************************************/

// Fetch and display staff records
function fetchStaff() {
    fetch('/api/staff') // API endpoint to get staff records
        .then(response => response.json())
        .then(data => {
            const staffList = document.getElementById('staffList');
            staffList.innerHTML = '';
            data.forEach(staff => {
                const row = document.createElement('tr');
                row.innerHTML = `
                    <td>${staff.id}</td>
                    <td>${staff.firstName}</td>
                    <td>${staff.lastName}</td>
                    <td>${staff.role}</td>
                    <td>${staff.contactNumber}</td>
                    <td>${staff.email}</td>
                    <td>${staff.address}</td>
                    <td>
                        <button onclick="editStaff(${staff.id})">Edit</button>
                        <button onclick="deleteStaff(${staff.id})">Delete</button>
                    </td>
                `;
                staffList.appendChild(row);
            });
        })
        .catch(error => console.error('Error fetching staff:', error));
}

// Function to add new staff
function addStaff() {
    const staffName = document.getElementById('staffName').value;
    const staffRole = document.getElementById('staffRole').value;
    const staffContact = document.getElementById('staffContact').value;
    const staffEmail = document.getElementById('staffEmail').value;
    const staffAddress = document.getElementById('staffAddress').value;

    const staffData = {
        firstName: staffName,
        role: staffRole,
        contactNumber: staffContact,
        email: staffEmail,
        address: staffAddress,
    };

    fetch('/api/staff', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(staffData),
    })
        .then(response => response.json())
        .then(() => {
            fetchStaff(); // Refresh the staff list
            clearInputFields();
        })
        .catch(error => console.error('Error adding staff:', error));
}

// Function to edit staff (Populate input fields with selected staff data)
function editStaff(id) {
    // Implement fetching staff data by ID and populating input fields
    fetch(`/api/staff/${id}`)
        .then(response => response.json())
        .then(staff => {
            document.getElementById('staffName').value = staff.firstName;
            document.getElementById('staffRole').value = staff.role;
            document.getElementById('staffContact').value = staff.contactNumber;
            document.getElementById('staffEmail').value = staff.email;
            document.getElementById('staffAddress').value = staff.address;
            document.getElementById('addStaffButton').innerText = 'Update Staff';
            document.getElementById('addStaffButton').setAttribute('onclick', `updateStaff(${id})`);
        })
        .catch(error => console.error('Error fetching staff for edit:', error));
}

// Function to update staff
function updateStaff(id) {
    const staffData = {
        firstName: document.getElementById('staffName').value,
        role: document.getElementById('staffRole').value,
        contactNumber: document.getElementById('staffContact').value,
        email: document.getElementById('staffEmail').value,
        address: document.getElementById('staffAddress').value,
    };

    fetch(`/api/staff/${id}`, {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(staffData),
    })
        .then(response => response.json())
        .then(() => {
            fetchStaff(); // Refresh the staff list
            clearInputFields();
        })
        .catch(error => console.error('Error updating staff:', error));
}

// Function to delete staff
function deleteStaff(id) {
    fetch(`/api/staff/${id}`, {
        method: 'DELETE',
    })
        .then(() => fetchStaff()) // Refresh the staff list
        .catch(error => console.error('Error deleting staff:', error));
}

// Function to clear input fields
function clearInputFields() {
    document.getElementById('staffName').value = '';
    document.getElementById('staffRole').value = '';
    document.getElementById('staffContact').value = '';
    document.getElementById('staffEmail').value = '';
    document.getElementById('staffAddress').value = '';
}

// Initial fetch of staff records when the page loads
document.addEventListener('DOMContentLoaded', fetchStaff);

/************************************************************************ Bills *****************************************************************************************************/

// Function to fetch and display bills
async function fetchBills() {
    const response = await fetch(apiUrl);
    const bills = await response.json();
    const billsList = document.getElementById('billsList');
    billsList.innerHTML = '';

    bills.forEach(bill => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${bill._id}</td>
            <td>${bill.patientId}</td>
            <td>${bill.amount}</td>
            <td>${bill.status}</td>
            <td>${new Date(bill.billDate).toLocaleDateString()}</td>
            <td>
                <button onclick="updateBill('${bill._id}')">Update</button>
                <button onclick="deleteBill('${bill._id}')">Delete</button>
            </td>
        `;
        billsList.appendChild(row);
    });
}

// Function to add a bill
async function addBill() {
    const patientName = document.getElementById('billPatient').value;
    const billAmount = document.getElementById('billAmount').value;

    const response = await fetch(apiUrl, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            patientId: patientName, // Assuming patientName is the patientId for this example
            amount: billAmount,
            status: 'Pending', // Set default status
            billDate: new Date()
        }),
    });

    if (response.ok) {
        fetchBills(); // Refresh bills
    } else {
        alert('Failed to add bill');
    }
}

// Function to update a bill
async function updateBill(billId) {
    const newAmount = prompt('Enter new bill amount:');
    if (newAmount) {
        const response = await fetch(`${apiUrl}/${billId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ amount: newAmount }),
        });

        if (response.ok) {
            fetchBills(); // Refresh bills
        } else {
            alert('Failed to update bill');
        }
    }
}

// Function to delete a bill
async function deleteBill(billId) {
    const confirmDelete = confirm('Are you sure you want to delete this bill?');
    if (confirmDelete) {
        const response = await fetch(`${apiUrl}/${billId}`, {
            method: 'DELETE',
        });

        if (response.ok) {
            fetchBills(); // Refresh bills
        } else {
            alert('Failed to delete bill');
        }
    }
}

// Initial fetch
fetchBills();