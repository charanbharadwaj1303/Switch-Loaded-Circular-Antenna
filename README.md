# Switch-Loaded Circular Antenna

![Switch-Loaded Circular Antenna diagram](docs/images/example-flow.svg)

**Reconfigurable RF systems**

A switch-loaded circular antenna research project.

Part of [Charan's completed-project portfolio](https://github.com/charanbharadwaj1303).

## Repository status

This is a documentation and reconstructed-example edition of an existing project. Original project files were not available for this publication. The example is newly authored educational code, not the historical implementation.

## Included

- [Technical notes](docs/TECHNICAL_NOTES.md): illustrative data flow, assumptions, and validation procedure.
- [Reconstructed example](examples/reconstructed/example.py) and [automated checks](tests/test_example.py).
- [Provenance](PROVENANCE.md): source limitations and publication boundaries.

## Run the example checks

Requires Python 3. Run from the repository root:

```sh
python -m unittest discover -s tests -v
```

Uses only the Python standard library. Tests check example behaviour with synthetic inputs; they do not validate the completed project or physical hardware.

## Evidence and limitations

Actual switch count, loading network, bias circuit, geometry, switch models, operating bands, and measured results are unavailable.

No experimental measurements, simulation plots, research achievements, or hardware performance claims are supplied. Individual contributions and collaborator credits require original records.

See the [reproduction and evidence guide](docs/REPRODUCTION.md) and [validation record](docs/VALIDATION.md).
