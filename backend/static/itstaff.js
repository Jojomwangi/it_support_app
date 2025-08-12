async function loadIssues() {
  const res = await fetch('/api/issues');
  const issues = await res.json();
  const tbody = document.querySelector('#issuesTable tbody');
  tbody.innerHTML = '';

  issues.forEach(issue => {
    const row = document.createElement('tr');
    row.innerHTML = `
      <td>${issue.id}</td>
      <td>${issue.title}</td>
      <td>${issue.urgency}</td>
      <td>${issue.status}</td>
      <td>
        <select data-id="${issue.id}">
          <option value="Pending" ${issue.status === 'Pending' ? 'selected' : ''}>Pending</option>
          <option value="In Progress" ${issue.status === 'In Progress' ? 'selected' : ''}>In Progress</option>
          <option value="Resolved" ${issue.status === 'Resolved' ? 'selected' : ''}>Resolved</option>
        </select>
      </td>
    `;
    tbody.appendChild(row);
  });

  // Add event listeners for status update dropdowns
  document.querySelectorAll('#issuesTable select').forEach(select => {
    select.addEventListener('change', async (e) => {
      const issueId = e.target.getAttribute('data-id');
      const newStatus = e.target.value;

      const res = await fetch(`/api/issues/${issueId}/status`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ status: newStatus })
      });

      if (res.ok) {
        alert('Status updated!');
        loadIssues(); // Refresh the table
      } else {
        alert('Failed to update status');
      }
    });
  });
}

// Load issues when the page loads
window.addEventListener('DOMContentLoaded', loadIssues);
