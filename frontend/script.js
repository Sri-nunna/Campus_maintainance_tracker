
// Flask backend URL
const API_URL = "http://127.0.0.1:5000";


// Get HTML elements
const requestForm = document.getElementById("requestForm");
const locationInput = document.getElementById("location");
const descriptionInput = document.getElementById("description");

const formMessage = document.getElementById("formMessage");
const requestsTableBody = document.getElementById("requestsTableBody");
const requestsMessage = document.getElementById("requestsMessage");

const statusFilter = document.getElementById("statusFilter");
const refreshBtn = document.getElementById("refreshBtn");


// Function to display maintenance requests
async function loadRequests() {

    requestsTableBody.innerHTML = `
        <tr>
            <td colspan="5">Loading requests...</td>
        </tr>
    `;

    requestsMessage.textContent = "";

    try {

        let url = `${API_URL}/requests`;

        // Apply status filter if selected
        if (statusFilter.value !== "all") {
            url += `?status=${encodeURIComponent(statusFilter.value)}`;
        }

        const response = await fetch(url);

        const requests = await response.json();

        if (!response.ok) {
            throw new Error(requests.error || "Unable to load requests");
        }

        // Check whether requests are available
        if (requests.length === 0) {

            requestsTableBody.innerHTML = `
                <tr>
                    <td colspan="5">No maintenance requests found.</td>
                </tr>
            `;

            return;
        }

        // Clear previous table content
        requestsTableBody.innerHTML = "";

        // Display each request
        requests.forEach(item => {

            const row = document.createElement("tr");

            const statusLabel = item.status.replace("_", " ");

            row.innerHTML = `
                <td>${item.request_id}</td>
                <td>${escapeHTML(item.location)}</td>
                <td>${escapeHTML(item.description)}</td>

                <td>
                    <span class="status-badge status-${item.status}">
                        ${statusLabel}
                    </span>
                </td>

                <td>
                    <select
                        class="status-select"
                        data-id="${item.request_id}"
                    >
                        <option value="open"
                            ${item.status === "open" ? "selected" : ""}>
                            Open
                        </option>

                        <option value="in_progress"
                            ${item.status === "in_progress" ? "selected" : ""}>
                            In Progress
                        </option>

                        <option value="resolved"
                            ${item.status === "resolved" ? "selected" : ""}>
                            Resolved
                        </option>
                    </select>
                </td>
            `;

            requestsTableBody.appendChild(row);

        });

    }

    catch (error) {

        requestsTableBody.innerHTML = `
            <tr>
                <td colspan="5">Unable to load requests.</td>
            </tr>
        `;

        requestsMessage.textContent = error.message;
    }
}


// Escape user-provided text before displaying it in HTML
function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[character]);
}


// Function to submit a new maintenance request
requestForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const location = locationInput.value.trim();
    const description = descriptionInput.value.trim();

    formMessage.textContent = "";

    if (!location || !description) {
        formMessage.textContent = "Please enter all required details.";
        return;
    }

    try {

        const response = await fetch(`${API_URL}/requests`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                location: location,
                description: description
            })

        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Unable to submit request");
        }

        formMessage.textContent =
            `Request #${result.request_id} submitted successfully!`;

        formMessage.style.color = "green";

        // Clear form after successful submission
        requestForm.reset();

        // Reload requests table
        await loadRequests();

    }

    catch (error) {

        formMessage.textContent = error.message;
        formMessage.style.color = "red";
    }

});


// Function to update maintenance request status
requestsTableBody.addEventListener("change", async function(event) {

    if (!event.target.classList.contains("status-select")) {
        return;
    }

    const requestId = event.target.dataset.id;
    const newStatus = event.target.value;

    try {

        const response = await fetch(
            `${API_URL}/requests/${requestId}/status`,
            {
                method: "PATCH",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    status: newStatus
                })
            }
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Unable to update status");
        }

        requestsMessage.textContent =
            `Request #${requestId} status updated successfully!`;

        requestsMessage.style.color = "green";

        // Reload table with updated status
        await loadRequests();

    }

    catch (error) {

        requestsMessage.textContent = error.message;
        requestsMessage.style.color = "red";

        // Reload to restore the actual database status
        await loadRequests();
    }

});


// Filter requests when status changes
statusFilter.addEventListener("change", loadRequests);


// Refresh button
refreshBtn.addEventListener("click", loadRequests);


// Load all requests when the page opens
loadRequests();
