with open("/tmp/file_attachments/base64/--T4 Eco (Fusion x2, Converter x5).txt", "r") as f:
    content = f.read()

search = """for i = 1, #builderNames do
    local builderName = builderNames[i]
    local nBuildOptions = #unitDefs[builderName].buildoptions
    unitDefs[builderName].buildoptions[nBuildOptions + 1] = armdf
    unitDefs[builderName].buildoptions[nBuildOptions + 2] = lootboxplatinum
end"""

replace = """for i = 1, #builderNames do
    local builderName = builderNames[i]
    if unitDefs[builderName] then
        unitDefs[builderName].buildoptions = unitDefs[builderName].buildoptions or {}
        local nBuildOptions = #unitDefs[builderName].buildoptions
        unitDefs[builderName].buildoptions[nBuildOptions + 1] = armdf
        unitDefs[builderName].buildoptions[nBuildOptions + 2] = lootboxplatinum
    end
end"""

content = content.replace(search, replace)

with open("/tmp/file_attachments/base64/--T4 Eco (Fusion x2, Converter x5).txt", "w") as f:
    f.write(content)
