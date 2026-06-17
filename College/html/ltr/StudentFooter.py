#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

print("""
<style>
/* ===== Footer Styling ===== */
footer {
    background: linear-gradient(135deg, #6a11cb, #2575fc);
    color: #fff;
    text-align: center;
    padding: 18px 10px;
    margin-top: 80px;
    border-radius: 12px 12px 0 0;
    font-size: 15px;
    letter-spacing: 0.5px;
    box-shadow: 0 -3px 10px rgba(0,0,0,0.2);
    transition: all 0.3s ease;
    width: 100%;
    bottom: 0;
}

/* Hover Animation */
footer:hover {
    background: linear-gradient(135deg, #2575fc, #6a11cb);
    transform: translateY(-3px);
    box-shadow: 0 -6px 18px rgba(0,0,0,0.3);
}

/* Highlighted Text */
footer span {
    font-weight: 600;
    color: #ffda79;
}

/* Smooth Section Animation */
section {
    display: none;
    animation: fadeIn 0.6s ease;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(15px); }
    to { opacity: 1; transform: translateY(0); }
}

/* ===== Responsive Footer ===== */
@media (max-width: 992px) {
    footer {
        font-size: 14px;
        padding: 15px 8px;
    }
}

@media (max-width: 768px) {
    footer {
        font-size: 13px;
        padding: 12px 6px;
        margin-top: 60px;
    }
}

@media (max-width: 576px) {
    footer {
        font-size: 12px;
        padding: 10px 5px;
        margin-top: 50px;
        border-radius: 10px 10px 0 0;
    }
    footer span {
        display: block;
        margin-top: 3px;
    }
}
</style>

<footer>
    © 2025 <span>Student Portal</span> | Developed by <span>Dipali N.Chavan</span>
</footer>

<script>
document.addEventListener("DOMContentLoaded", function() {
    const sections = ['marks','attendance','syllabus','assignment','timetable','subject'];
    sections.forEach(name => {
        const card = document.getElementById(name + 'Card');
        const section = document.getElementById(name + 'Section');
        if (card && section) {
            card.addEventListener('click', () => {
                sections.forEach(n => {
                    const sec = document.getElementById(n + 'Section');
                    if (sec) sec.style.display = 'none';
                });
                section.style.display = 'block';
                window.scrollTo({ top: section.offsetTop - 50, behavior: 'smooth' });
            });
        }
    });
});
</script>

<!-- Bootstrap Bundle (for dropdowns, collapse, etc.) -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
""")
