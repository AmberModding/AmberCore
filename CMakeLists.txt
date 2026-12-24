cmake_minimum_required(VERSION 3.18)
project(AmberCore C CXX ASM)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

if(NOT ANDROID)
    # Host build: unit tests only.
    enable_testing()
    add_executable(manifest_test tests/manifest_test.cpp src/json.cpp src/manifest.cpp)
    target_include_directories(manifest_test PRIVATE src)
    add_test(NAME manifest_test COMMAND manifest_test)
    return()
endif()

# OFF keeps the symbols (same code and addresses), to read crash backtraces.
option(ARKML_STRIP "Strip the built library" ON)

# Vendored with one documented change, see third_party/angelscript/VERSION.txt.
set(AS_DIR ${CMAKE_CURRENT_SOURCE_DIR}/third_party/angelscript)
file(GLOB AS_SOURCES CONFIGURE_DEPENDS ${AS_DIR}/source/*.cpp)
add_library(angelscript_static STATIC
    ${AS_SOURCES}
    ${AS_DIR}/source/as_callfunc_arm64_gcc.S
    ${AS_DIR}/add_on/scriptarray/scriptarray.cpp
    ${AS_DIR}/add_on/scriptbuilder/scriptbuilder.cpp
    ${AS_DIR}/add_on/scriptdictionary/scriptdictionary.cpp
    ${AS_DIR}/add_on/scriptmath/scriptmath.cpp
    ${AS_DIR}/add_on/scriptstdstring/scriptstdstring.cpp
    ${AS_DIR}/add_on/scriptstdstring/scriptstdstring_utils.cpp)
target_include_directories(angelscript_static PUBLIC ${AS_DIR}/include ${AS_DIR}/add_on)
target_compile_options(angelscript_static PRIVATE -O2 -fvisibility=hidden -fPIC -fno-strict-aliasing -w)

# The file name is what the installers and the Zygisk module load.
add_library(arkmodloader SHARED
    src/crash.cpp
    src/dispatch.cpp
    src/elfsym.cpp
    src/engine.cpp
    src/events.cpp
    src/hook.cpp
    src/json.cpp
    src/log.cpp
    src/main.cpp
    src/manifest.cpp
    src/mods.cpp
    src/pak.cpp
    src/sdk.cpp
    src/ui_forward.cpp
    src/script/api.cpp
    src/script/host.cpp
    src/script/native_hook.cpp
    src/script/ue.cpp)
target_include_directories(arkmodloader PRIVATE include src)
target_compile_options(arkmodloader PRIVATE -fvisibility=hidden -O2 -Wall)
target_link_libraries(arkmodloader PRIVATE angelscript_static log dl)
target_link_options(arkmodloader PRIVATE -static-libstdc++ -Wl,--gc-sections $<$<BOOL:${ARKML_STRIP}>:-s>)

# Loads the loader into the game on rooted phones, see module.
add_library(arkml_zygisk SHARED module/zygisk/module.cpp)
target_compile_options(arkml_zygisk PRIVATE -fvisibility=hidden -fno-exceptions -fno-rtti -fno-threadsafe-statics -O2 -Wall)
target_link_libraries(arkml_zygisk PRIVATE log)
target_link_options(arkml_zygisk PRIVATE -static-libstdc++ -Wl,--gc-sections $<$<BOOL:${ARKML_STRIP}>:-s>)
