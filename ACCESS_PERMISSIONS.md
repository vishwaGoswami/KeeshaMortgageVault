Customer/Admin Access Permissions

1. Publically accessible pages

-> Home
-> Mortgage options/services
-> Calculators
-> Book consultations
-> Contact Us
-> About Us

2. Customer access(After the registration and login completed of customer)

* Customer information need while registration:
Email, Username, Firstname, Lastname, Password, Confirm-password 
(Other details will be enterd by customer by profile page).

-> View their dashboard.
-> Manage their profile.
-> Book mortgage consultations.
-> Submit mortgage enquiries.
-> Upload and manage their mortgage documents.
-> View their consultation information.

2. Admin access(Admin will be created through django's createsuperuser)

-> Access the custom admin dashboard.
-> Manage customer accounts.
-> Manage mortgage products/options.
-> View and manage mortgage enquiries.
-> Manage consultation requests.
-> Monitor platform activities.

* For Security and Authentication,

Django's built-in features like authenticate(), login(), logout(), password-hashing system, @loginrequired(), roll-based access control, superuser creation will be used.