# Certificate CRM System

A comprehensive Flask-based CRM system for bulk production and customization of certificates with automatic PDF generation.

## Features

- **Certificate Templates Management**: Create and manage multiple certificate templates with custom branding
- **Program Management**: Set up programs/courses with start and end dates
- **Participant Management**: 
  - Add individual participants
  - Bulk upload participants via CSV
  - Track participant status
- **Certificate Generation**:
  - Generate individual certificates with customizable details
  - Bulk generate certificates for all program participants
  - Automatic certificate numbering
  - PDF export with professional formatting
- **Web-Based Dashboard**: 
  - Intuitive UI for managing certificates
  - Quick actions for common tasks
  - Status tracking for all participants

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup

1. Clone or download the project to your machine

2. Navigate to the project directory:
```bash
cd c:\certifates
```

3. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Make sure your virtual environment is activated

2. Run the Flask application:
```bash
python run.py
```

3. Open your browser and navigate to:
```
http://localhost:5000
```

## Project Structure

```
c:\certifates/
├── app/
│   ├── __init__.py           # Flask app factory
│   ├── models.py             # Database models
│   ├── routes.py             # Application routes
│   └── certificate_generator.py  # PDF generation logic
├── templates/                # HTML templates
├── static/
│   ├── css/
│   │   └── style.css        # Styling
│   └── js/
│       └── main.js          # Client-side JavaScript
├── uploads/                  # Uploaded CSV files
├── certificates/             # Generated PDF certificates
├── config.py                 # Configuration settings
├── run.py                    # Application entry point
└── requirements.txt          # Python dependencies
```

## Database Models

### CertificateTemplate
- Stores certificate template configurations
- Defines certificate numbering prefix
- Can be reused across multiple programs

### Program
- Represents a course or training program
- Links to a certificate template
- Contains start and end dates

### Participant
- Represents a student/trainee
- Linked to a program
- Tracks certificate generation status

### Certificate
- Represents a generated certificate
- Links to a participant
- Stores file path and generation date

## Usage

### 1. Create a Certificate Template
- Go to Templates → New Template
- Enter template name and certificate prefix
- The default prefix is "CYB" for Cybnix

### 2. Create a Program
- Go to Programs → New Program
- Select a certificate template
- Enter program name, description, start date, and end date

### 3. Add Participants
- **Single Addition**: Participants → Add Participant
- **Bulk Upload**: Participants → Bulk Upload
  - Prepare a CSV file with columns: `name` (or `full_name`) and `email`
  - Upload the CSV to add multiple participants at once

### 4. Generate Certificates
- **Individual**: Click "Generate" next to a participant
- **Bulk**: Use the bulk generation feature for all participants in a program
- Customize signatory details (name, position, company)
- Certificates are automatically assigned unique numbers based on the template prefix

### 5. Download Certificates
- Once generated, certificates appear as "generated" status
- Click "Download" to get the PDF file

## CSV Format for Bulk Upload

Example CSV file:

```csv
name,email
John Doe,john@example.com
Jane Smith,jane@example.com
Bob Johnson,bob@example.com
```

or

```csv
full_name,email
Alice Brown,alice@example.com
Charlie Davis,charlie@example.com
Eva Martinez,eva@example.com
```

## Customization

### Certificate PDF Template
Edit the `_draw_body()` method in `app/certificate_generator.py` to customize the certificate content and layout.

### Styling
Modify `static/css/style.css` to customize the web interface appearance.

### Configuration
Edit `config.py` to change:
- Database location
- Maximum upload file size
- Folder paths for uploads and certificates

## Technologies Used

- **Backend**: Flask 2.3.3, SQLAlchemy
- **Database**: SQLite
- **PDF Generation**: ReportLab
- **Frontend**: HTML5, CSS3, JavaScript
- **File Handling**: PIL (Pillow)

## Troubleshooting

### Database Issues
If you encounter database errors, delete `certificates.db` and the system will recreate it on the next run.

### Certificate Generation Issues
- Ensure the `certificates/` folder exists and is writable
- Check that all dependencies are installed: `pip install -r requirements.txt`

### Port Already in Use
If port 5000 is already in use, you can change it in `run.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

## Future Enhancements

- Email integration for sending certificates
- Multiple certificate templates per program
- Digital signatures on certificates
- Certificate verification system
- Batch editing of participant details
- Export reports (Excel, PDF)
- User authentication and role management

## License

This project is provided as-is for certificate management purposes.

## Support

For issues or questions, refer to the troubleshooting section or check the application logs.
