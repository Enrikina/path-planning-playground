#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <pybind11/complex.h>

#define FORCE_IMPORT_ARRAY
#include <xtensor-python/pyarray.hpp>
#include <xtensor-python/pytensor.hpp>

#include "a_star_solver.hpp"

namespace py = pybind11;

PYBIND11_MODULE(path_planning_cpp, m) {
    xt::import_numpy();

    m.doc() = "Path planning algorithms implemented in C++ with Python bindings";

    py::class_<SolverOutput>(m, "SolverOutput")
        .def_readonly("new_frontier", &SolverOutput::new_frontier)
        .def_readonly("finished", &SolverOutput::finished)
        .def_readonly("just_visited_path", &SolverOutput::just_visited_path);

    py::class_<AStarSolver>(m, "AStarSolver")
        .def(py::init<>())
        .def("re_init", &AStarSolver::re_init, py::arg("start"), py::arg("end"), py::arg("grid"))
        .def("solve", &AStarSolver::solve);
}