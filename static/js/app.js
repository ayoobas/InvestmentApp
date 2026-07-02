// Utility Functions
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

async function fetchAPI(endpoint, method = 'GET', data = null, isFormData = false) {
    const headers = {
        'X-CSRFToken': getCookie('csrftoken')
    };
    
    if (!isFormData) {
        headers['Content-Type'] = 'application/json';
    }

    const options = {
        method: method,
        headers: headers
    };

    if (data) {
        options.body = isFormData ? data : JSON.stringify(data);
    }

    try {
        const response = await fetch(endpoint, options);
        // Handle no content
        if (response.status === 204) return { ok: response.ok, status: response.status, data: {} };
        const result = await response.json().catch(() => ({}));
        return { ok: response.ok, status: response.status, data: result };
    } catch (error) {
        console.error("API Error:", error);
        return { ok: false, data: { error: "Network error occurred." } };
    }
}

function showToast(message, type = 'success') {
    const toastContainer = document.getElementById('toastContainer');
    if (!toastContainer) return;
    
    const toastHTML = `
        <div class="toast align-items-center text-white bg-${type === 'success' ? 'success' : 'danger'} border-0 mb-2" role="alert" aria-live="assertive" aria-atomic="true">
            <div class="d-flex">
                <div class="toast-body fw-bold">
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>
            </div>
        </div>
    `;
    toastContainer.insertAdjacentHTML('beforeend', toastHTML);
    const toastEl = toastContainer.lastElementChild;
    const toast = new bootstrap.Toast(toastEl);
    toast.show();
    
    toastEl.addEventListener('hidden.bs.toast', () => toastEl.remove());
}

async function handleLogout() {
    const res = await fetchAPI('/api/logout/', 'POST');
    if (res.ok) {
        window.location.href = '/';
    } else {
        showToast('Logout failed', 'danger');
    }
}
