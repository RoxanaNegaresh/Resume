# Resume ![photo_2025-08-17_16-12-44](https://github.com/user-attachments/assets/8724ca25-2f07-410f-99db-81eaae6f871a)
##  Setup


 **Clone the repository**  
```bash
git clone https://github.com/RoxanaNegaresh/Resume.git
cd Short-Link
```
**Create a virtual environment**
```bash

python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate   # Linux/Mac
```
**Install dependencies**
```bash

pip install -r requirements.txt
```
**Run migrations**
```bash

python manage.py migrate
```
**Run the server**
```bash

python manage.py runserver
```
Now open your browser and visit:
 http://127.0.0.1:8000/

