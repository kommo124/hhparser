import requests

def show_all_vacancies(page_number, search_term, choose_area):
    params = {
    'text': search_term,
    'area': choose_area,
    'per_page': 5,
    'page': page_number

    }


    response = requests.get('https://api.hh.ru/vacancies', params=params)
    data = response.json()


    for vacancy in data['items']:
        print(f"ID: {vacancy['id']}")
        print(f"Название: {vacancy['name']}")
        print(f"Компания: {vacancy['employer']['name']}")
        print(f"Город: {vacancy['area']['name']}")
        # print(f"Зарплата: {vacancy['salary']['from']}")
        print(f"Ссылка на вакансию: {vacancy['alternate_url']}")
        print("-"*50)

def select_terms():
    print("Most popular regions: \nМосква - 1\nСанкт-Петербург - 2\nМосковская область - 3\nКраснодарский край - 35\nСвердловская область - 5\nНовосибирская область - 4\nРеспублика Татарстан - 88\nРостовская область - 23\nНижегородская область - 66\nРеспублика Башкортостан - 72")
    print("-" * 50)
    page_number = int(input("Select page: "))
    show_all_vacancies(page_number, search_term=input("Enter search term: "), choose_area=input("Choose ur region: "))