import os
from app import create_app, db
from app.models import CertificateTemplate, Program, Participant, Certificate

if __name__ == '__main__':
    app = create_app(os.getenv('FLASK_ENV', 'development'))
    
    # Create default template if it doesn't exist
    with app.app_context():
        db.create_all()
        
        # Check if default template exists
        if not CertificateTemplate.query.filter_by(name='Default Cybnix Template').first():
            default_template = CertificateTemplate(
                name='Default Cybnix Template',
                description='Default certificate template for Cybnix',
                template_file='default_template.html',
                certificate_number_prefix='CYB'
            )
            db.session.add(default_template)
            db.session.commit()
            print("Default template created!")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
