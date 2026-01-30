document.addEventListener('DOMContentLoaded', function() {
    const searchInput = document.querySelector('input[name="q"]');
    const searchForm = document.querySelector('form[action*="search"]');
    
    if (!searchInput) return;
    
    // Create dropdown for live results
    const dropdown = document.createElement('div');
    dropdown.id = 'live-search-results';
    dropdown.style.display = 'none';
    dropdown.style.position = 'absolute';
    dropdown.style.top = '100%';
    dropdown.style.left = '0';
    dropdown.style.right = '0';
    dropdown.style.backgroundColor = 'white';
    dropdown.style.border = '1px solid #bdc3c7';
    dropdown.style.borderRadius = '4px';
    dropdown.style.maxHeight = '400px';
    dropdown.style.overflowY = 'auto';
    dropdown.style.zIndex = '1000';
    dropdown.style.boxShadow = '0 2px 8px rgba(0,0,0,0.1)';
    
    // Position relative container
    const container = searchForm.parentElement;
    container.style.position = 'relative';
    container.appendChild(dropdown);
    
    let debounceTimer;
    
    searchInput.addEventListener('input', function() {
        clearTimeout(debounceTimer);
        const query = this.value.trim();
        
        if (query.length < 2) {
            dropdown.style.display = 'none';
            return;
        }
        
        debounceTimer = setTimeout(() => {
            fetch(`/dashboard/api/live-search/?q=${encodeURIComponent(query)}`)
                .then(response => response.json())
                .then(data => {
                    displayResults(data, query);
                })
                .catch(error => console.error('Search error:', error));
        }, 300);
    });
    
    // Close dropdown when clicking outside
    document.addEventListener('click', function(e) {
        if (e.target !== searchInput && !dropdown.contains(e.target)) {
            dropdown.style.display = 'none';
        }
    });
    
    function displayResults(data, query) {
        let html = '';
        let hasResults = false;
        
        // Teachers
        if (data.teachers.length > 0) {
            hasResults = true;
            html += '<div style="padding: 10px; border-bottom: 1px solid #ecf0f1;"><strong>Teachers</strong></div>';
            data.teachers.forEach(teacher => {
                html += `<div style="padding: 8px 10px; cursor: pointer; hover: #f9f9f9;" class="search-result" data-type="teacher" data-id="${teacher.id}">
                    <div style="font-weight: 500;">${teacher.name}</div>
                    <div style="font-size: 0.85rem; color: #7f8c8d;">${teacher.subject}</div>
                </div>`;
            });
        }
        
        // Courses
        if (data.courses.length > 0) {
            hasResults = true;
            html += '<div style="padding: 10px; border-bottom: 1px solid #ecf0f1; margin-top: 5px;"><strong>Courses</strong></div>';
            data.courses.forEach(course => {
                html += `<div style="padding: 8px 10px; cursor: pointer;" class="search-result" data-type="course" data-id="${course.id}">
                    <div style="font-weight: 500;">${course.code} - ${course.name}</div>
                </div>`;
            });
        }
        
        // Students
        if (data.students.length > 0) {
            hasResults = true;
            html += '<div style="padding: 10px; border-bottom: 1px solid #ecf0f1; margin-top: 5px;"><strong>Students</strong></div>';
            data.students.forEach(student => {
                html += `<div style="padding: 8px 10px; cursor: pointer;" class="search-result" data-type="student" data-id="${student.id}">
                    <div style="font-weight: 500;">${student.name}</div>
                    <div style="font-size: 0.85rem; color: #7f8c8d;">Grade: ${student.grade}</div>
                </div>`;
            });
        }
        
        // Enrollments
        if (data.enrollments.length > 0) {
            hasResults = true;
            html += '<div style="padding: 10px; border-bottom: 1px solid #ecf0f1; margin-top: 5px;"><strong>Enrollments</strong></div>';
            data.enrollments.forEach(enrollment => {
                html += `<div style="padding: 8px 10px; cursor: pointer;" class="search-result" data-type="enrollment" data-id="${enrollment.id}">
                    <div style="font-weight: 500;">${enrollment.student}</div>
                    <div style="font-size: 0.85rem; color: #7f8c8d;">${enrollment.course}</div>
                </div>`;
            });
        }
        
        if (!hasResults) {
            html = '<div style="padding: 10px; text-align: center; color: #7f8c8d;">No results found</div>';
        }
        
        // Add "View all results" link
        html += `<div style="padding: 10px; border-top: 1px solid #ecf0f1; text-align: center;">
            <a href="/dashboard/search/?q=${encodeURIComponent(query)}" style="color: #3498db; text-decoration: none; font-size: 0.9rem;">View all results →</a>
        </div>`;
        
        dropdown.innerHTML = html;
        dropdown.style.display = 'block';
        
        // Add click handlers
        document.querySelectorAll('.search-result').forEach(result => {
            result.addEventListener('click', function() {
                const type = this.dataset.type;
                const id = this.dataset.id;
                let url = '';
                
                switch(type) {
                    case 'teacher':
                        url = `/dashboard/teachers/${id}/`;
                        break;
                    case 'course':
                        url = `/dashboard/courses/${id}/`;
                        break;
                    case 'student':
                        url = `/dashboard/students/${id}/`;
                        break;
                    case 'enrollment':
                        url = `/dashboard/enrollments/`;
                        break;
                }
                
                if (url) window.location.href = url;
            });
            
            // Hover effect
            result.addEventListener('mouseover', function() {
                this.style.backgroundColor = '#f9f9f9';
            });
            result.addEventListener('mouseout', function() {
                this.style.backgroundColor = 'transparent';
            });
        });
    }
});
