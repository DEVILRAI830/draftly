package com.project.Draftly.service;
import java.util.*;
import com.project.Draftly.dto.GenerateRequest;
import com.project.Draftly.model.History;
import com.project.Draftly.repository.HistoryRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;

@Service
public class GenerateService {

    @Autowired
    public RestTemplate restTemplate;
    @Autowired
    public HistoryRepository historyRepository;

    public Object generateProject(GenerateRequest request){

        String flaskUrl = "http://localhost:5000/generate";

        Object response = restTemplate.postForObject(
                flaskUrl,
                request,
                Object.class
        );

        History history = new History();
        history.setSkills(request.getSkills());
        history.setLevel(request.getLevel());
        history.setProject(request.toString());

        historyRepository.save(history);

        return response;
    }

    public List<History> getHistory(){
        return historyRepository.findAll();
    }
}
