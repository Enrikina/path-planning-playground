#include <pybind11/pybind11.h>
#include "include/a_star_solver.hpp"

namespace py = pybind11;

PYBIND11_MODULE(astar_module, m) {
    py::class_<AStarSolver>(m, "AStarSolver")
        .def(py::init<>()) // Constructor
        .def("solve", &AStarSolver::solve);
}