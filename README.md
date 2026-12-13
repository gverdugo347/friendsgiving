## friendsgiving

A Django app for planning Friendsgiving with your close friends anywhere! Each friend just says what dish they're going to bring, say how long they've invested in it, whether it has any allergy ingredients, and how many people it can feed. The dashboard shows every dish with charts, and friends can update or delete their dish (please don't).

## Project struture
```
friendsgiving/
├── manage.py                 # Django command line tool
├── requirements.txt          # Python dependencies
├── Dockerfile                # Builds the container 
├── .dockerignore             #  Files left out of the container
├── erd.png                   # Simple ERD picture of the model
├── .github/
│   ├── workflows/
│       └── docker.yml             # github action that builds and publishes the container
├── friendsgiving_site/             
│   ├── settings.py                #Django settings
│   └── urls.py                    # The urls 
└── potluck/
    ├── models.py                  #friend and dish models
    ├── admin.py                   #registers the models 
    ├── forms.py                   #dishform
    ├── views.py                   #dashboard, create, update, delete, and export views
    ├── urls.py                    #App URLs
    ├── test_putluck.py                   #tests out everything!
    ├── fixtures/               
    │  └── starter.json            #starter imaginary friends and dishes       
    └── templates/
        ├── dashboard.html         #dashboard with chart.js charts
        ├── dish_form.html         #bring or edit a dish
        └── dish_delete.html       #confirm deleting a dish   
```
## where to find each requirement 
```
- Form: "/dishes/new" (plus Edit and Delete on each dish)
- Dashboard: "/"
- Admin: "/admin/"
- Models: "Friend" and "Dish" in "potluck/models.py"
- Excel export: "/export/"
- Docker: "Dockerfile"
- Github action: ".github/workflows/docker.yml"
- Tests: "potluck/tests.py"
```

## ERD
![ERD](erd.png)

## Run it 
```
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Websites URL
Open "http://127.0.0.1:8000" ADD YOUR FRIENDS ON ADMIN FIRST SO THEY SHOW UP ON THE FORM!!!

## run it with docker
```
docker build -t friendsgiving .
docker run --rm -p 8000:8000 friendsgiving
```

## Admin Details
To sign into the admin page, you have to create a user first:
'''
python manage.py createsuperuser
'''

## Run the Tests
```
python manage.py test
```
