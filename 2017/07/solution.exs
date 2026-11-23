input = IO.read(:stdio, :eof)

defmodule Program do
    defstruct name: "", weight: 0, above: MapSet.new()
end

defmodule Solution do
    def parse(input) do
        input
        |> String.split("\n", trim: true)
        |> Enum.map(fn raw ->
            case Regex.run(~r/([a-z]+) \((\d+)\)(?: -> (.*))?/, raw, capture: :all_but_first) do
                [name, weight, above] ->
                    %Program{
                        name: name,
                        weight: String.to_integer(weight),
                        above: MapSet.new(String.split(above, ", "))
                    }
                [name, weight] ->
                    %Program{name: name, weight: String.to_integer(weight)}
            end
        end)
    end

    def get_bottom(programs) do
        all_programs =
            programs
            |> Enum.map(fn program -> program.name end)
            |> MapSet.new()
        all_above =
            programs
            |> Enum.reduce(MapSet.new(), fn program, acc ->
                MapSet.union(acc, program.above)
            end)
        [bottom] = MapSet.difference(all_programs, all_above) |> MapSet.to_list()
        bottom
    end

    def part1(programs) do
        get_bottom(programs)
    end

    def get_balancing_weight(program_map, name) do
        program = Map.get(program_map, name)
        if MapSet.size(program.above) == 0 do
            {program.weight, 0}
        else
            {byValue, total, fixed} =
                program.above
                |> Enum.map(fn pg -> {pg, get_balancing_weight(program_map, pg)} end)
                |> Enum.reduce({Map.new(), 0, 0}, fn {above, {weight, fixed}}, {byValue, total, in_fixed} ->
                    {Map.put(byValue, weight, MapSet.put(Map.get(byValue, weight, MapSet.new()), above)), total + weight, if fixed > 0 do
                        fixed else in_fixed
                    end}
                end)
            new_total = total + program.weight
            if fixed > 0 do
                {new_total, fixed}
            else
                if map_size(byValue) == 1 do
                    {new_total, 0}
                else
                    correct =
                        Map.keys(byValue)
                        |> Enum.find(fn key -> MapSet.size(Map.get(byValue, key)) > 1 end)
                    wrong =
                        Map.keys(byValue)
                        |> Enum.find(fn key -> MapSet.size(Map.get(byValue, key)) == 1 end)
                    [wrong_weight_name] = MapSet.to_list(Map.get(byValue, wrong))
                    {new_total, Map.get(program_map, wrong_weight_name).weight + correct - wrong}
                end
            end
        end
    end

    def part2(programs) do
        program_map =
            programs
            |> Enum.reduce(Map.new(), fn program, acc ->
                Map.put(acc, program.name, program)
            end)

        {_total, offset} = get_balancing_weight(program_map, get_bottom(programs))
        offset
    end
end

parsed = Solution.parse(input)
IO.puts("Part 1: #{Solution.part1(parsed)}")
IO.puts("Part 2: #{Solution.part2(parsed)}")
