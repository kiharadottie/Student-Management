import './homepage.css';

function Homepage() {
    return (
        <div className="homepage">

            <div className="welcome-section">
                <div>
                    <span className="welcome-label">
                        STUDENT MANAGEMENT SYSTEM
                    </span>

                    <h1>Welcome Back!</h1>

                    <p>
                        Manage your students, organize records
                        and get assistance from your AI chatbot.
                    </p>
                </div>

                <div className="welcome-icon">
                    <span>🎓</span>
                </div>
            </div>

            <div className="dashboard-heading">
                <h2>Quick Access</h2>
                <p>Choose what you would like to do today.</p>
            </div>

            <div className="dashboard-cards">

                <div className="dashboard-card">
                    <div className="card-icon blue">
                        <span>👨‍🎓</span>
                    </div>

                    <h3>Student Database</h3>

                    <p>
                        Add, view and manage student records
                        in one place.
                    </p>
                </div>

                <div className="dashboard-card">
                    <div className="card-icon purple">
                        <span>🤖</span>
                    </div>

                    <h3>AI Assistant</h3>

                    <p>
                        Ask questions and get intelligent
                        answers from your AI chatbot.
                    </p>
                </div>

                <div className="dashboard-card">
                    <div className="card-icon green">
                        <span>📊</span>
                    </div>

                    <h3>Student Management</h3>

                    <p>
                        Keep your student information
                        organized and accessible.
                    </p>
                </div>

            </div>

            <div className="homepage-footer">
                <p>
                    &copy; 2026 Student Management System. All rights reserved.
                </p>
            </div>

        </div>
    );
}

export default Homepage;
