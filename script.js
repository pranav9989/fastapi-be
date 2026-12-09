const API_URL = "https://vanarp-fastapi.onrender.com";

async function createEmployee() {

    const emp_id = document.getElementById("create_id").value;
    const emp_name = document.getElementById("create_name").value;
    const age = document.getElementById("create_age").value;
    const salary = document.getElementById("create_salary").value;
    const designation = document.getElementById("create_designation").value;

    const response = await fetch(
        `${API_URL}/employees?emp_id=${emp_id}&emp_name=${emp_name}&age=${age}&salary=${salary}&designation=${designation}`,
        {
            method: "POST"
        }
    );

    const data = await response.json();

    alert(data.message || data.detail);
}

async function getEmployee() {

    const id = document.getElementById("search_id").value;

    const response = await fetch(
        `${API_URL}/employees/${id}`
    );

    const data = await response.json();

    document.getElementById("employeeResult").textContent =
        JSON.stringify(data, null, 4);
}

async function getAllEmployees() {

    const response = await fetch(
        `${API_URL}/employees`
    );

    const data = await response.json();

    let output = "";

    data.forEach(emp => {

        output += `
            <div class="employee-card">
                <p><strong>ID:</strong> ${emp.emp_id}</p>
                <p><strong>Name:</strong> ${emp.emp_name}</p>
                <p><strong>Age:</strong> ${emp.age}</p>
                <p><strong>Salary:</strong> ${emp.salary}</p>
                <p><strong>Designation:</strong> ${emp.designation}</p>
            </div>
        `;

    });

    document.getElementById("employeesList").innerHTML =
        output;
}

async function updateEmployee() {

    const emp_id = document.getElementById("update_id").value;
    const emp_name = document.getElementById("update_name").value;
    const age = document.getElementById("update_age").value;
    const salary = document.getElementById("update_salary").value;
    const designation = document.getElementById("update_designation").value;

    const response = await fetch(
        `${API_URL}/employees/${emp_id}?emp_name=${emp_name}&age=${age}&salary=${salary}&designation=${designation}`,
        {
            method: "PUT"
        }
    );

    const data = await response.json();

    alert(data.message || data.detail);
}

async function deleteEmployee() {

    const emp_id = document.getElementById("delete_id").value;

    const response = await fetch(
        `${API_URL}/employees/${emp_id}`,
        {
            method: "DELETE"
        }
    );

    const data = await response.json();

    alert(data.message || data.detail);

    getAllEmployees();
}