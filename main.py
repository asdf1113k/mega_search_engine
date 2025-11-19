import requests as rq, sys

def mega_search_engine(selected_search_engine = None, search_query = None):
    from url import dict_url, names_keys_list
    """делает поиск по добавленным в него поисковика. Инфа для отладчиков: в функцию есть import не видный с основного файла"""
    print("-" * 10 ,"поиск по всем поисковикам (что я добавил) v1.2" ,"-" * 10 )


    if selected_search_engine == None:
        selected_search_engine:str = (
            input(f"""{"-"*40}\nвыберите через что будете искать (выведены не все поисковики)
        0 - all
        1 - google
        2 - yandex
        3 - bing 
        4 - phind (нейронка. Не сделано)
        5 - tineye (поиск по url фото. Не сделано)
        q - exit
        ---:"""))
        if selected_search_engine == "q":
            sys.exit()
        try:
            selected_search_engine:int = int(selected_search_engine)
        except ValueError:
            raise ValueError("в selected_search_engine можно вводить только числа !!!")

        if selected_search_engine > len(names_keys_list):
            raise ValueError("ведите корректно число выбора поисковика")


    if search_query == None:
        search_query: str = input('введите поисковой запрос: ').strip()


    if selected_search_engine == 0:
        for value in dict_url.values():
            try:
                response = rq.get(value + search_query)
            except Exception:
                response = rq.get(value[0] + search_query + value[1])
            print(response.url)


    elif selected_search_engine <= len(names_keys_list):
        key = names_keys_list[selected_search_engine - 1]
        url_search_engine = dict_url.get(key)
        try:
            response = rq.get(url_search_engine + search_query)
        except Exception:
            response = rq.get(url_search_engine[0] + search_query + url_search_engine[1])
        print(response.url)

    repeat_func = input("запустить функцию заново?\n 1 = yes\n любой символ = no\n: ")
    if repeat_func == "1":
        mega_search_engine()



if __name__ == '__main__':
    mega_search_engine()
