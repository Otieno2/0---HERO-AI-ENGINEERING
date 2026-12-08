class Pipeline:
    def __init__(self, processors):
        self.processors = list(processors)

    def __len__(self):                    # len(pipeline)
        return len(self.processors)

    def __iter__(self):                   # for p in pipeline
        return iter(self.processors)

    def __getitem__(self, i):             # pipeline[0]
        return self.processors[i]

    def __repr__(self):                   # debugger, lists
        names = ", ".join(type(p).__name__ for p in self.processors)
        return f"Pipeline([{names}])"
