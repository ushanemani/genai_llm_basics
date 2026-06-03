import pytest
import json
import os
from src.main import Project

class TestProject:
    @pytest.fixture
    def project(self):
        os.environ['ANTHROPIC_API_KEY'] = 'sk-test'
        return Project()
    
    def test_init(self, project):
        assert project.name
        assert project.description
    
    def test_load_data(self, project):
        data = project.load_sample_data()
        assert 'data_points' in data
        assert len(data['data_points']) > 0
    
    def test_process_data(self, project):
        data = project.load_sample_data()
        processed = project.process_data(data)
        assert 'total_value' in processed
        assert 'average_value' in processed
    
    def test_json(self, project):
        data = project.load_sample_data()
        json_str = json.dumps(data)
        restored = json.loads(json_str)
        assert restored['project'] == data['project']

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
