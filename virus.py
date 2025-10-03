import os

def win_get_lua():

    import requests
    from zipfile import ZipFile
    lua_url: str = 'https://sourceforge.net/projects/luabinaries/files/5.4.2/Tools%20Executables/lua-5.4.2_Win64_bin.zip/download'

    lua = requests.get(lua_url)

    with open("lua.bin.zip", "wb") as file:
        file.write(lua.content)

    with ZipFile('lua.bin.zip', 'r') as file:
        file.extractall('./lua/')

    os.remove('lua.bin.zip')

def linux_get_lua():

    import requests
    import tarfile
    lua_url: str = "https://www.lua.org/ftp/lua-5.4.8.tar.gz"

    lua = requests.get(lua_url)

    with open("lua.tar.gz", "wb") as file:
        file.write(lua.content)

    with tarfile.open("lua.tar.gz") as file:
        file.extractall('./')

    os.remove('lua.tar.gz')
    os.system('make all -C lua-5.4.8/')
    os.system('rm -rf lua-5.4.8/')

lua_code = '''
math.randomseed(os.time() + (os.clock() * 1000000))
for i = 1, 10 do math.random() end

local chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
local ext_chars = "abcdefghijklmnopqrstuvwxyz"

local function random_char()
    return chars:sub(math.random(1, #chars), math.random(1, #chars))
end

local function random_string(len)
    local t = {}
    for j = 1, len do t[j] = random_char() end
    return table.concat(t)
end

local function random_extension(len)
    local t = {}
    for j = 1, len do
        t[j] = ext_chars:sub(math.random(1, #ext_chars), math.random(1, #ext_chars))
    end
    return "." .. table.concat(t)
end

local function unique_filename(name_len, ext_len)
    local name
    local tries = 0
    repeat
        local filename = random_string(name_len) .. random_extension(ext_len)
        local f = io.open(filename, "r")
        if f then
            f:close()
            name = nil
        else
            name = filename
        end
        tries = tries + 1
        if tries > 1000 then error("Could not find a unique filename after 1000 attempts.") end
    until name
    return name
end

local num_files = 10000
local name_length = 8
local ext_length = 8

for i = 1, num_files do
    local filename = unique_filename(name_length, ext_length)
    local file = io.open(filename, "w")
    if file then
        file:write(i)
        file:close()
    end
end
'''

def linux_run_lua():

    with open("file.lua", 'w') as file:
        file.write(lua_code)

    os.system('lua file.lua')

def win_run_lua():

    with open("file.lua", 'w') as file:
        file.write(lua_code)

    os.system('.\\lua\\lua54.exe file.lua')


if os.name == 'posix':
    linux_get_lua()
    linux_run_lua()
else:
    win_get_lua()
    win_run_lua()

os.remove('file.lua')
os.remove('main.py')
