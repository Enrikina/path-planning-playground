cmake_minimum_required(VERSION 3.14)
project(path_planning_sim_cpp)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

include(FetchContent)

FetchContent_Declare(
    xtl
    GIT_REPOSITORY https://github.com/xtensor-stack/xtl.git
    GIT_TAG        0.7.5
)

FetchContent_Declare(
    xtensor
    GIT_REPOSITORY https://github.com/xtensor-stack/xtensor.git
    GIT_TAG        0.24.0
)

FetchContent_Declare(
    xtensor-python
    GIT_REPOSITORY https://github.com/xtensor-stack/xtensor-python.git
    GIT_TAG        0.26.1
)

FetchContent_Declare(
    pybind11
    GIT_REPOSITORY https://github.com/pybind/pybind11.git
    GIT_TAG        v2.11.1
)

FetchContent_MakeAvailable(xtl xtensor xtensor-python pybind11)

pybind11_add_module(path_planning_cpp
    src/bindings.cpp
    src/a_star_solver.cpp
)

target_include_directories(path_planning_cpp PUBLIC include)
target_link_libraries(path_planning_cpp PRIVATE xtensor xtensor-python)
