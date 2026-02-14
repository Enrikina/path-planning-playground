#include "a_star_solver.hpp"
#include <iostream>

AStarSolver::AStarSolver() {
    this->re_init({0,0}, {0,0}, {{0}});
}

void AStarSolver::re_init(tuple<int, int> start, tuple<int, int> end, const xt::xtensor<int, 2>& grid) {
    // Reset the inputs.
    this->start = start;
    this->end = end;
    this->grid = grid;

    // Reset the discovery and visited.
    this->clear_discovery();

    // Put the start node in discovery. Nullptr parent.
    AStarNode start_node = AStarNode(this->get_score(this->start, 0), 0, start, {start});
    this->discovery.emplace(start_node);

    // Empty the set.
    this->visited.clear(); 
}

void AStarSolver::clear_discovery() {
    this->discovery = std::priority_queue<AStarNode, vector<AStarNode>, greater<AStarNode>>();
}

vector<AStarNode> AStarSolver::get_successors(const AStarNode& node) const {
    vector<tuple<int, int>> directions = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};

    auto [cur_x, cur_y] = node.pose;

    vector<AStarNode> succs = {};
    succs.reserve(4);

    for (tuple<int, int> direction : directions) {
        auto [delta_x, delta_y] = direction;
        int new_x = cur_x + delta_x;
        int new_y = cur_y + delta_y;

        if (0 <= new_x && new_x < this->grid.shape()[0] && 
        0 <= new_y && new_y < this->grid.shape()[1] && 
        this->grid(new_x, new_y) != 1) {
            tuple<int, int> new_pose = {new_x, new_y};
            auto just_visited_path = node.just_visited_path;
            just_visited_path.push_back(new_pose);

            AStarNode start_node = AStarNode(this->get_score(new_pose, node.steps_taken + 1), node.steps_taken + 1, new_pose, just_visited_path);

            succs.emplace_back(start_node);
        }
    }

    return succs;
}

int AStarSolver::get_score(tuple<int, int> pose, int steps_taken) const {
    auto [end_x, end_y] = this->end;
    auto [curr_x, curr_y] = pose;

    int distance_to_goal = abs(end_y - curr_y) + abs(end_x - curr_x);
    return distance_to_goal + steps_taken;
}

SolverOutput AStarSolver::solve() {

    while (!this->discovery.empty()) {
        AStarNode current_node = this->discovery.top();
        this->discovery.pop();

        if (this->visited.count(current_node.pose)) {
            continue;
        }
        this->visited.insert(current_node.pose);

        if (current_node.pose == this->end) {
            return SolverOutput({}, true, current_node.just_visited_path);
        }

        auto succs = this->get_successors(current_node);
        vector<tuple<int, int>> new_frontier = {};

        for(auto succ: succs) {
            this->discovery.emplace(succ);
            new_frontier.emplace_back(succ.just_visited_path.back());
        }

        return SolverOutput(new_frontier, false, current_node.just_visited_path);

    }

    // Fail state. Return give up output.
    return SolverOutput{{}, false, {this->start}};
}

