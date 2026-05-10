import requests

pixela_endpoint = "https://pixe.la/v1/users"

class AuthenticationFailed(Exception):
    pass
class GraphNotFound(Exception):
    pass

ANY_USER = False

while not ANY_USER:
    user_input = input("Do you have an exiting account on Pixela?(Yes/No) ").lower()

    if user_input == "yes":
        try:
            PIXELA_username = input("Enter your username: ")
            PIXELA_token = input("Enter your token: ")
            header = {
            "X-USER-TOKEN":PIXELA_token
            }
            body = {
                "newToken":PIXELA_token
            }
            response = requests.put(url=f"{pixela_endpoint}/{PIXELA_username}",headers=header,json=body)
            if response.status_code == 200:
                ANY_USER = True
            else:
                raise AuthenticationFailed
        except AuthenticationFailed:
            print("No user data found, please try again.")
    elif user_input == "no":
        try:
            PIXELA_username = input("Enter username [Validation rule: [a-z][a-z0-9-]{1,32}]: ")
            PIXELA_token = input("Enter token [Validation rule: [ -~]{8,128}]: ")
            user_params={
                "token":PIXELA_token,
                "username":PIXELA_username,
                "agreeTermsOfService":"yes",
                "notMinor":"yes"
                }
            response = requests.post(url=pixela_endpoint,json=user_params)
            if response.status_code == 200:
                ANY_USER = True
            else:
                raise AuthenticationFailed
        except AuthenticationFailed:
            print("Could not create your account, please try again with different username: ")
    else:
        print("Invalid input, pleaase try again!")


header = {
        "X-USER-TOKEN":PIXELA_token
        }

def create_graph(id,name,unit,type,color):
    graph_endpoint = f"{pixela_endpoint}/{PIXELA_username}/graphs"
    graph_config = {
    "id":id,
    "name":name,
    "unit":unit,
    "type":type,
    "color":color
    }
    response = requests.post(url=graph_endpoint,json=graph_config,headers=header)
    print(response.text)


def add_pixel(date,quantity,id):
    pixel_add_endpoint = f"{pixela_endpoint}/{PIXELA_username}/graphs/{id}"
    pixel_data = {
    "date":date,
    "quantity":quantity
        }
    response = requests.post(url=pixel_add_endpoint,json=pixel_data,headers=header)
    print(response.text)

def update_pixel(date,quantity,id):
    pixel_update_delete_endpoint = f"{pixela_endpoint}/{PIXELA_username}/graphs/{id}/{date}"
    pixel_update_data = {
    "quantity":quantity
        }
    response = requests.put(url=pixel_update_delete_endpoint,json=pixel_update_data,headers=header)
    print(response.text)

def delete_pixel(date,id):
    pixel_update_delete_endpoint = f"{pixela_endpoint}/{PIXELA_username}/graphs/{id}/{date}"
    response = requests.delete(url=pixel_update_delete_endpoint,headers=header)
    print(response.text)

def delete_graph(id):
    graph_delete_endpoint = f"{pixela_endpoint}/{PIXELA_username}/graphs/{id}"
    response = requests.delete(url=graph_delete_endpoint,headers=header)
    print(response.text)

graph_list = []
pixel_colors = ["green","red","blue","yellow","purple","black"]
pixel_j_colors = ["shibafu","momiji","sora","ichou","ajisai","kuro"]

GRAPH_SESSION = True

while GRAPH_SESSION:

    user_graph = input(f"Please enter the graph ID you wanna work with, you currently have the following graphs {graph_list}\nType 'create' if you want to create a graph, type 'add' if you wanna add an existing graph id from your pixela or type 'exit' to exit this session: ").lower()
    date = input("Please enter the date you wanna work with in this session (format: yyyymmdd): ")
    if user_graph in graph_list:
        graph_id = user_graph
        del_graph = input("Do you want to delete the graph?(yes/no)").lower()
        if del_graph == "yes":
            delete_graph(graph_id)
        elif del_graph == "no":
            PIXEL_SESSION = True
            while PIXEL_SESSION:
                pixel_work = input("What do want to do, \ntype 'add' to add a new pixel, type 'update' to update the existing pixel, type 'delete' to delete the pixel or type 'exit' to exit the pixel part: ").lower()
                date = input("Please enter the date you wanna work with in this session (format: yyyymmdd): ")
                if pixel_work == "add":
                    add_quantity = input("Enter thr entry: ")
                    add_pixel(date=date,quantity=add_quantity,id=graph_id)
                elif pixel_work == "update":
                    update_quantity = input("Enter the updated quantity: ")
                    update_pixel(date=date,quantity=update_quantity,id=graph_id)
                elif pixel_work == "delete":
                    delete_pixel(date=date,id=graph_id)
                elif pixel_work == "exit":
                    PIXEL_SESSION = False
                else:
                    print("Invalid input")
        else:
            print("Invalid input")

    elif user_graph == "create":
        graph_id = input("Enter grapgh id [Validation rule: ^[a-z][a-z0-9-]{1,16}]: ")
        graph_name = input("Enter the name for your graph: ")
        graph_unit = input("Enter the quantity you want to record in graph (eg: kg,hour,etc): ")
        grapgh_type = input("Enter the type of quantity 'int' or 'float you will record: ")
        pixel_temp_color = input(f"Choose color for pixels in graph {pixel_colors}: ").lower()
        if pixel_temp_color in pixel_colors:
            pixel_color = pixel_j_colors[pixel_colors.index(pixel_temp_color)]
        else:
            print("Invalid input")
        create_graph(id=graph_id,name=graph_name,unit=graph_unit,type=grapgh_type,color=pixel_color)
        graph_list.append(graph_id)

    elif user_graph == "add":
        existing_id = input("Please enter the graph id: ").lower()
        try:
            graph_stats_endpoint = f"{pixela_endpoint}/{PIXELA_username}/graphs/{existing_id}/stats"
            graph_response = requests.get(url=graph_stats_endpoint)
            if graph_response.status_code == 200:
                graph_list.append(existing_id)
            else:
                raise GraphNotFound
        except GraphNotFound:
            print("Failed to fetch graph details, please try again.")

    elif user_graph == "exit":
        GRAPH_SESSION = False
    else:
        print("No graph found")