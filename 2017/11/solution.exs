input = IO.read(:stdio, :eof)

defmodule State do
    defstruct x: 0, y: 0

    def move("n", state), do: %{state | y: state.y - 2}
    def move("s", state), do: %{state | y: state.y + 2}
    def move("ne", state), do: %State{x: state.x + 1, y: state.y - 1}
    def move("nw", state), do: %State{x: state.x - 1, y: state.y - 1}
    def move("se", state), do: %State{x: state.x + 1, y: state.y + 1}
    def move("sw", state), do: %State{x: state.x - 1, y: state.y + 1}

    def distance(state) do
        x = abs(state.x)
        y = abs(state.y)

        if x <= y do
            x + div(y - x, 2)
        else
            x
        end
    end
end

defmodule Solution do
    def parse(input) do
        input
        |> String.split(",")
    end

    def part1(input) do
        input
        |> Enum.reduce(%State{}, &State.move/2)
        |> State.distance()
    end

    def part2(input) do
        {_state, farthest} =
            input
            |> Enum.reduce({%State{}, 0}, fn dir, {state, farthest} ->
                new_state = State.move(dir, state)
                {new_state, max(farthest, State.distance(new_state))}
            end)
        farthest
    end
end

parsed = Solution.parse(input)
IO.puts("Part 1: #{Solution.part1(parsed)}")
IO.puts("Part 2: #{Solution.part2(parsed)}")
