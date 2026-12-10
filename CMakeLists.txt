cmake_minimum_required(VERSION 3.16)
project(flairbeam CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(NiobiumFhetch REQUIRED)

add_executable(flairbeam_keygen  app/keygen.cpp)
add_executable(flairbeam_encrypt app/encrypt.cpp)
add_executable(flairbeam_server  app/server.cpp)
add_executable(flairbeam_decrypt app/decrypt.cpp)

foreach(tgt flairbeam_keygen flairbeam_encrypt flairbeam_server flairbeam_decrypt)
    target_link_libraries(${tgt} PRIVATE Niobium::niobium_fhetch)
endforeach()
