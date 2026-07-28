// Main JavaScript file for Showroom Sales Analytics

// Format currency
function formatCurrency(amount) {
    return '₹' + amount.toLocaleString('en-IN');
}

// Format date
function formatDate(dateString) {
    var date = new Date(dateString);
    return date.toLocaleDateString('en-IN', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}

// Show notification
function showNotification(message, type) {
    var alertClass = type === 'success' ? 'alert-success' : 'alert-danger';
    var notification = '<div class="alert ' + alertClass + ' alert-dismissible fade show" role="alert">' +
        message +
        '<button type="button" class="btn-close" data-bs-dismiss="alert"></button>' +
        '</div>';
    return notification;
}

// Get current month
function getCurrentMonth() {
    var now = new Date();
    return now.toLocaleString('en-IN', { month: 'long', year: 'numeric' });
}

// Validate phone number
function validatePhone(phone) {
    var phonePattern = /^[0-9]{10}$/;
    return phonePattern.test(phone);
}

// Export to Excel function (placeholder)
function exportToExcel() {
    alert('Excel export feature coming soon!');
}

// Export to PDF function (placeholder)
function exportToPDF() {
    alert('PDF export feature coming soon!');
}

// Initialize tooltips
document.addEventListener('DOMContentLoaded', function() {
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
});

// API helper functions
var API = {
    get: function(url, callback) {
        $.ajax({
            url: url,
            method: 'GET',
            success: function(response) {
                callback(response);
            },
            error: function(error) {
                console.error('API Error:', error);
            }
        });
    },
    
    post: function(url, data, callback) {
        $.ajax({
            url: url,
            method: 'POST',
            contentType: 'application/json',
            data: JSON.stringify(data),
            success: function(response) {
                callback(response);
            },
            error: function(error) {
                console.error('API Error:', error);
            }
        });
    },
    
    put: function(url, data, callback) {
        $.ajax({
            url: url,
            method: 'PUT',
            contentType: 'application/json',
            data: JSON.stringify(data),
            success: function(response) {
                callback(response);
            },
            error: function(error) {
                console.error('API Error:', error);
            }
        });
    }
};
