#include "include/a_star_solver.hpp"
#include <iostream>

AStarSolver::AStarSolver() {
    this->re_init({0,0}, {0,0}, {{0}});
}

void AStarSolver::re_init(tuple<int, int> start, tuple<int, int> end, xt::xtensor<int, 2> grid) {
    // Reset the inputs.
    this->start = start;
    this->end = end;
    this->grid = grid;

    // Reset the discovery and visited.
    this->clear_discovery();

    // Put the start node in discovery. Nullptr parent.
    AStarNode* 
}

void AStarSolver::clear_discovery() {
    this->discovery = std::priority_queue<AStarNode, vector<AStarNode>, greater<AStarNode>>();
}

SolverOutput AStarSolver::solve() {
    // Stub
    return SolverOutput{};
}

