test_settings={
    "theme":"dark",
    "volume": 10,
    "name":"brown"
}
def add_setting(setting_base, setting_new):
    #new_thing
    key_s,val_s = setting_new
    key_s = key_s.lower()
    if isinstance(val_s,str):
        val_s = val_s.lower()
    #already in?
    base_key_list = list(setting_base.keys())
    if key_s in base_key_list:
        return f"Setting '{key_s}' already exists! Cannot add a new setting with this name."
    setting_base.update({key_s:val_s})
    return f"Setting '{key_s}' added with value '{val_s}' successfully!"

def update_setting(setting_base, setting_new):
    #new_thing
    key_s,val_s = setting_new
    key_s = key_s.lower()
    if isinstance(val_s,str):
        val_s = val_s.lower()
    #already in?
    base_key_list = list(setting_base.keys())
    if key_s not in base_key_list:
        return f"Setting '{key_s}' does not exist! Cannot update a non-existing setting."
    
    setting_base.update({key_s:val_s})
    return f"Setting '{key_s}' updated to '{val_s}' successfully!"

def delete_setting (setting_base, setting_del):
    #already in?
    base_key_list = list(setting_base.keys())

    if isinstance(setting_del,str):
        setting_del = setting_del.lower()
        if setting_del in base_key_list:
            setting_base.pop(setting_del)
            return f"Setting '{setting_del}' deleted successfully!"
        else:
            return "Setting not found!"
     
def view_settings(setting_base):
    if setting_base == {}:
        return "No settings available."
    
    setting_format = f"Current User Settings:\n"
    for i,d in setting_base.items():
        setting_format += f"{i.capitalize()}: {d}\n"
    return setting_format

# print(add_setting(test_settings,("vlume", 10)))
# print(update_setting(test_settings,("volume", 100)))
# print(delete_setting(test_settings,"volume"))
print(view_settings(test_settings))
