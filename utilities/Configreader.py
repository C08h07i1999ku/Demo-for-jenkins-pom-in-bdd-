from configparser import RawConfigParser

config = RawConfigParser()
config.read("C:/PythonProject1/PythonProject/PythonProject/demo_for_jenkins_bdd/Configurations/config.ini")

class Configurations:
    @staticmethod
    def get_url():
        url = config.get('admin','url')
        return url

    @staticmethod
    def get_browser():
        browser = config.get('admin','browser')
        return browser
