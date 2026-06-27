def update_server_config(file_path,key,value):

    with open(file_path,"r") as file:
        lines = file.readlines()
    
    with open(file_path,"w") as file:
        for i in lines:
            if key in i:
                file.write(key + "=" + value + '\n')
            else:
                file.write(i)

file_path = 'server.conf'
key = "MAX_CONNECTIONS"
value = "1000"

update_server_config(file_path,key,value)