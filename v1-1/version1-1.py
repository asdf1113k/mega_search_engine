# Замечания по коду на githab
# 1. Создать лист из урлов(URL)
# 2. Все запросы вынести в функцию. где аргумент номер урла из лист.Возврат - собственно ответ.
# 3. if search_selection == "0": запихать в цикл, где внутри функция обработки запроса

import requests as rq, time

def timer(func):
    def wrapper(*args, **kwargs):
        start_t = time.perf_counter()
        func(*args, **kwargs)
        end_t = time.perf_counter()
        result_t = end_t - start_t


        print(f"времени заняло на выполнение: {result_t:.4f} сек")

    return wrapper



@timer
def mega_search_engine():
    print("-" * 10 ,"поиск по всем поиковикам (что я добавил) v1.1" ,"-" * 10 )
    while True:
        search_selection:str = (
            input(f"""{"-"*40}\nвыберите через что будете искать 
        0 - all
        1 - google
        2 - yandex
        3 - bing 
        4 - phind
        5 - tineye
        q - exit
        ---:"""))
        if search_selection == "q": break;

        search = ""

        if search == "0":
            print(":( - не коректный поисковой запрос возможны ошибки")

        if search_selection == "0":
            search: str = input('введите поисковой запрос (all):').strip()
            response_google = rq.get('https://www.google.com/search?q=' + search)
            response_yandex = rq.get('https://ya.ru/search/?text=' + search)
            response_bing = rq.get('https://www.bing.com/search?q=' + search + '&form=QBLH')
            response_yahoo = rq.get('https://ru.search.yahoo.com/search;?p=' + search)
            response_nova_rambler = rq.get('https://nova.rambler.ru/search?query=' + search)
            response_duckduckgo = rq.get('https://duckduckgo.com/?origin=funnel_home_website&t=h_&q=' + search + '&ia=web')
            response_brave = rq.get('https://search.brave.com/search?q=' + search + '&source=brave.com')
            response_perplexity = rq.get('https://www.perplexity.ai/search/' + search)
            response_phind = rq.get('https://www.phind.com/' + search)
            response_tineye = rq.get('https://tineye.com/search/' + search)
            print("google:", response_google.url)
            print("yandex:", response_yandex.url)
            print("bing:", response_bing.url)
            print("yahoo:", response_yahoo.url)
            print("nova.rambler:", response_nova_rambler.url)
            print("duckduckgo:", response_duckduckgo.url)
            print("brave:", response_brave.url)
            print("perplexity:", response_perplexity.url, '\n /|\ нейронка(работает не полноценно)')
            print("phind:", response_phind.url, '\n /|\ нейронка для программистов(работает не полноценно)')
            print("tineye:", response_tineye.url, "\n /|\ поиск по фото(только url адреса)")


        if search_selection == "1":
            search = input('введите поисковой запрос (google):')
            response_google = rq.get('https://www.google.com/search?q=' + search)
            print("google:", response_google.url)

        elif search_selection == "2":
            search = input('введите поисковой запрос (yandex):')
            response_yandex = rq.get('https://ya.ru/search/?text=' + search)
            print("yandex:", response_yandex.url)

        elif search_selection == "3":
            search = input('введите поисковой запрос (bing):')
            response_bing = rq.get('https://www.bing.com/search?q=' + search + '&form=QBLH')
            print("bing:", response_bing.url)

        elif search_selection == "4":
            search = input('введите поисковой запрос (phind):')
            response_phind = rq.get('https://www.phind.com/' + search)
            print("phind:", response_phind.url, '\n /|\ нейронка для программистов(работает не полноценно)')

        elif search_selection == "5":
            search = input('введите поисковой запрос (tineye):')
            response_tineye = rq.get('https://tineye.com/search/' + search)
            print("tineye:", response_tineye.url, "\n /|\ поиск по фото(только url адреса)")

        if search == "0":
            print(":( - не коректный поисковой запрос возможны ошибки")


def main():
    mega_search_engine()

if __name__ == "__main__":
    main()