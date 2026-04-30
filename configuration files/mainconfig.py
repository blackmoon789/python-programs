import configparser
#create object
config= configparser.ConfigParser()
#read file
config.read("configuration files\\config.ini")
#Access values
host = config['DATABASE']['host']
user = config['DATABASE']['user']
password = config['DATABASE']['password']
port = config['SETTINGS']['port']
debug = config['SETTINGS']['debug']
print("host:",host)
print("user:",user)
print("password:",password)
print("---------------------")
print("port:",port)
print("debug:",debug)