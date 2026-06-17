function openInquiry() {
    var sid = localStorage.getItem("id");
    if (sid !== null && sid !== "") {
        window.location.href = "InquiryListStudent.py?id=" + sid;
    } else {
        alert("Student ID not found. Please login again.");
    }
}