const backendURL = "http://192.168.0.15:5000";
async function loadStudents() {
    try {
        const response = await fetch(`${backendURL}/students`);
        const students = await response.json();

        const list = document.getElementById("student-list");
        list.innerHTML = ""; // clear existing list

        students.forEach(student => {
            const li = document.createElement("li");
            li.textContent = student.name;
            list.appendChild(li);
        });

    } catch (error) {
        console.error("Error fetching students:", error);
    }
}

// Run after page loads
window.onload = loadStudents;