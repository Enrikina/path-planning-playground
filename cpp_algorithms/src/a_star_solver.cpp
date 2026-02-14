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
    AStarNode start_node = AStarNode(this->get_score(this->start, 0), 0, start, {});
    this->discovery.emplace(start_node);

    // Empty the set.
    this->visited.clear(); 
}

void AStarSolver::clear_discovery() {
    this->discovery = std::priority_queue<AStarNode, vector<AStarNode>, greater<AStarNode>>();
}

vector<AStarNode> AStarSolver::get_successors(AStarNode node) {
    vector<tuple<int, int>> directions = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};

    auto [cur_x, cur_y] = node.pose;

    vector<AStarNode> succs = {};

    for (tuple<int, int> direction : directions) {
        auto [delta_x, delta_y] = direction;
        int new_x = cur_x + delta_x;
        int new_y = cur_y + delta_y;

        if (0 <= new_x && new_x < this->grid.shape()[0] && 
        0 <= new_y && new_y < this->grid.shape()[1] && 
        this->grid[new_x, new_y] != 1 && 
        !this->visited.count({new_x, new_y})) {
            tuple<int, int> new_pose = {new_x, new_y};
            auto path_until_now = node.path_until_now;
            path_until_now.push_back(new_pose);

            AStarNode start_node = AStarNode(this->get_score(new_pose, node.steps_taken + 1), node.steps_taken + 1, new_pose, path_until_now);

            succs.emplace_back(start_node);
            this->visited.insert(new_pose);
        }
    }

    return succs;
}

int AStarSolver::get_score(tuple<int, int> pose, int steps_taken) {
    auto [end_x, end_y] = this->end;
    auto [curr_x, curr_y] = pose;

    int distance_to_goal = abs(end_y - curr_y) + abs(end_x - curr_x);
    return distance_to_goal + steps_taken;
}

SolverOutput AStarSolver::solve() {

    while (!this->discovery.empty()) {
        AStarNode current_node = this->discovery.top();
        this->discovery.pop();

        if (current_node.pose == this->end) {
            return SolverOutput({}, true, current_node.path_until_now);
        }

        auto succs = this->get_successors(current_node);
        vector<tuple<int, int>> new_frontier = {};

        for(auto succ: succs) {
            this->discovery.emplace(succ);
            new_frontier.emplace_back(succ.path_until_now.back());
        }

        return SolverOutput(new_frontier, false, current_node.path_until_now);

    }

    // Fail state. Return give up output.
    return SolverOutput{{}, false, {this->start}};
}

